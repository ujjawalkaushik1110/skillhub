#!/usr/bin/env python3
"""SkillsHub: download skills from configured Git repositories and install across supported agents.

This tool does not execute skill-provided scripts. It clones upstream repositories, copies folders
containing a valid SKILL.md into ./skills, records provenance, and optionally invokes the community
`skills` CLI to link them to supported coding agents.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

from autonomy import (
    add_feedback as add_feedback_command,
    auto_update,
    discover as discover_command,
    recommend as recommend_command,
    self_update as self_update_command,
    setup_schedule,
    unschedule,
)

ROOT = Path(__file__).resolve().parents[1]
SOURCES_FILE = ROOT / "sources.json"
SOURCE_DIR = ROOT / "sources"
SKILLS_DIR = ROOT / "skills"
LOG_DIR = ROOT / "logs"
CATALOG_FILE = ROOT / "catalog.json"
MANAGED_MARKER = ".skillshub-managed.json"
IGNORE_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__", ".next", "dist", "build", "target", "vendor"}
IGNORE_FILES = {".DS_Store", "Thumbs.db"}

from ecosystem import (
    list_apps as ecosystem_list_apps,
    print_agents as ecosystem_print_agents,
    export_claude_desktop as ecosystem_export_claude,
    generate_configs as ecosystem_generate_configs,
)


def list_catalogs():
    data = load_sources()
    print("\nSKILL DISCOVERY SOURCES / CURATED INDEXES")
    for item in data.get("discovery_catalogs", []):
        print(f"- {item.get('name')}: {item.get('url')} — {item.get('kind', '')}")
    mcp_file = ROOT / "mcp_catalogs.json"
    if mcp_file.exists():
        mcp = json.loads(mcp_file.read_text(encoding="utf-8"))
        print("\nMCP / PLUGIN / EXTENSION / CONNECTOR DIRECTORIES (separate from skills)")
        for item in mcp.get("registries", []):
            print(f"- {item.get('name')}: {item.get('url')} — {item.get('description', '')}")
    print("\nTo add a source: py -3 scripts/skillshub.py add-source https://github.com/OWNER/REPO.git")
    return 0


def now_iso():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def load_sources():
    return json.loads(SOURCES_FILE.read_text(encoding="utf-8"))


def save_sources(data):
    SOURCES_FILE.write_text(json.dumps(data, indent=2), encoding="utf-8")


def run(cmd, cwd=None, check=True, capture=False):
    try:
        return subprocess.run(cmd, cwd=cwd, check=check, text=True,
                              stdout=subprocess.PIPE if capture else None,
                              stderr=subprocess.PIPE if capture else None)
    except FileNotFoundError as exc:
        raise RuntimeError(f"Required command not found: {cmd[0]}. Install it and try again.") from exc


def safe_id(value):
    value = re.sub(r"[^a-zA-Z0-9._-]+", "-", value.strip()).strip("-._").lower()
    return value or "source"


def git_checkout(repo):
    repo_id = safe_id(repo["id"])
    dest = SOURCE_DIR / repo_id
    url = repo["git_url"]
    branch = repo.get("branch") or "main"
    if (dest / ".git").is_dir():
        print(f"[UPDATE] {repo_id}")
        p = run(["git", "-C", str(dest), "fetch", "--depth", "1", "origin", branch], check=False, capture=True)
        if p.returncode != 0:
            # Registry-discovered repositories may use a default branch other than main.
            p = run(["git", "-C", str(dest), "fetch", "--depth", "1", "origin"], check=False, capture=True)
            if p.returncode != 0:
                print(f"  Warning: fetch failed; retaining cached source. {p.stderr.strip()[-400:]}")
                return dest
        p = run(["git", "-C", str(dest), "checkout", "-f", "FETCH_HEAD"], check=False, capture=True)
        if p.returncode != 0:
            print(f"  Warning: checkout failed; retaining cached source. {p.stderr.strip()[-400:]}")
        return dest
    if dest.exists():
        shutil.rmtree(dest)
    print(f"[DOWNLOAD] {repo_id} from {url}")
    p = run(["git", "clone", "--depth", "1", "--branch", branch, url, str(dest)], check=False, capture=True)
    if p.returncode != 0:
        if dest.exists():
            shutil.rmtree(dest, ignore_errors=True)
        # Many GitHub repositories use a default branch called master or another name.
        p = run(["git", "clone", "--depth", "1", url, str(dest)], check=False, capture=True)
    if p.returncode != 0:
        if dest.exists():
            shutil.rmtree(dest, ignore_errors=True)
        raise RuntimeError(p.stderr.strip() or f"git clone failed: {url}")
    return dest


def walk_skill_files(repo_root):
    for current, dirs, files in os.walk(repo_root, followlinks=False):
        cur = Path(current)
        dirs[:] = [d for d in dirs if d not in IGNORE_DIRS and not (cur / d).is_symlink()]
        if "SKILL.md" in files:
            skill_file = cur / "SKILL.md"
            if not skill_file.is_symlink() and skill_file.is_file():
                yield skill_file


def parse_frontmatter(skill_file):
    raw = skill_file.read_text(encoding="utf-8", errors="replace")
    match = re.match(r"\A\ufeff?---\s*\r?\n(.*?)\r?\n---(?:\s*\r?\n|$)", raw, re.S)
    if not match:
        return None, raw, "missing YAML frontmatter"
    meta = match.group(1)
    def field(key):
        m = re.search(r"(?m)^\s*" + re.escape(key) + r"\s*:\s*(.*?)\s*$", meta)
        if not m:
            return ""
        value = m.group(1).strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        return value
    name = field("name")
    desc = field("description")
    if not name:
        return {"name": name, "description": desc}, raw, "missing name"
    if not desc:
        return {"name": name, "description": desc}, raw, "missing description"
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) or len(name) > 64:
        return {"name": name, "description": desc}, raw, "name must be lowercase letters/numbers/hyphens, <=64 chars"
    if len(desc) > 1024:
        return {"name": name, "description": desc}, raw, "description exceeds 1024 characters"
    return {"name": name, "description": desc}, raw, None


def digest_tree(folder):
    h = hashlib.sha256()
    for path in sorted(folder.rglob("*")):
        if path.is_symlink() or not path.is_file():
            continue
        rel = path.relative_to(folder).as_posix()
        h.update(rel.encode("utf-8", errors="replace"))
        h.update(b"\0")
        try:
            h.update(path.read_bytes())
        except OSError:
            continue
        h.update(b"\0")
    return h.hexdigest()


def copy_safe_tree(source, target):
    """Copy regular files only; don't carry git metadata, caches or filesystem links into skills."""
    target.mkdir(parents=True, exist_ok=False)
    for current, dirs, files in os.walk(source, followlinks=False):
        cur = Path(current)
        rel = cur.relative_to(source)
        dirs[:] = [d for d in dirs if d not in IGNORE_DIRS and not (cur / d).is_symlink()]
        dest_dir = target / rel
        dest_dir.mkdir(parents=True, exist_ok=True)
        for filename in files:
            src = cur / filename
            if filename in IGNORE_FILES or src.is_symlink() or not src.is_file():
                continue
            try:
                shutil.copy2(src, dest_dir / filename)
            except OSError as exc:
                print(f"  Warning: skipped unreadable file {src}: {exc}")


def replace_skill_name(skill_file, new_name):
    raw = skill_file.read_text(encoding="utf-8", errors="replace")
    m = re.match(r"\A(\ufeff?---\s*\r?\n)(.*?)(\r?\n---(?:\s*\r?\n|$))", raw, re.S)
    if not m:
        return
    front = m.group(2)
    new_front, count = re.subn(r"(?m)^(\s*name\s*:\s*)(.*?)(\s*)$", lambda x: x.group(1) + new_name + x.group(3), front, count=1)
    if count:
        skill_file.write_text(m.group(1) + new_front + m.group(3) + raw[m.end():], encoding="utf-8")


def harvest():
    """Rebuild only previously hub-managed destination folders; leave manual skill folders intact."""
    SKILLS_DIR.mkdir(exist_ok=True)
    for path in SKILLS_DIR.iterdir():
        marker = path / MANAGED_MARKER
        if path.is_dir() and marker.is_file():
            shutil.rmtree(path, ignore_errors=True)
    existing_manual_names = {p.name.casefold() for p in SKILLS_DIR.iterdir() if p.is_dir()}
    candidates = []
    skipped = []
    data = load_sources()
    for repo in data.get("repositories", []):
        if not repo.get("enabled", True):
            continue
        repo_root = SOURCE_DIR / safe_id(repo["id"])
        if not repo_root.is_dir():
            continue
        for sf in walk_skill_files(repo_root):
            meta, raw, problem = parse_frontmatter(sf)
            if problem:
                skipped.append({"source": repo["id"], "path": sf.relative_to(repo_root).as_posix(), "reason": problem})
                continue
            skill_folder = sf.parent
            candidates.append({
                "source_id": repo["id"],
                "source_url": repo["git_url"].removesuffix(".git"),
                "source_path": skill_folder.relative_to(repo_root).as_posix(),
                "repo_root": repo_root,
                "folder": skill_folder,
                "name": meta["name"],
                "description": meta["description"],
                "digest": digest_tree(skill_folder),
            })
    # Stable source order and deterministic conflict handling.
    chosen = []
    digest_seen = set()
    for item in candidates:
        if item["digest"] in digest_seen:
            continue
        digest_seen.add(item["digest"])
        chosen.append(item)
    name_counts = {}
    for item in chosen:
        key = item["name"].casefold()
        name_counts[key] = name_counts.get(key, 0) + 1
    used = set(existing_manual_names)
    catalog = {"generated_at": now_iso(), "skill_count": 0, "skills": [], "skipped_invalid": skipped}
    for item in chosen:
        original = item["name"]
        dest_name = original
        if name_counts[original.casefold()] > 1 or dest_name.casefold() in used:
            suffix = safe_id(item["source_id"])
            base = original[:max(1, 64 - len(suffix) - 2)].rstrip("-")
            dest_name = f"{base}--{suffix}"
            dest_name = dest_name[:64].rstrip("-")
            n = 2
            while dest_name.casefold() in used:
                tail = f"-{n}"
                dest_name = f"{base[:64-len(suffix)-len(tail)-2].rstrip('-')}--{suffix}{tail}"[:64]
                n += 1
            # Folder/name must be unique; adjust only metadata slug, documenting it in provenance.
        target = SKILLS_DIR / dest_name
        try:
            copy_safe_tree(item["folder"], target)
            if dest_name != original:
                replace_skill_name(target / "SKILL.md", dest_name)
            source_meta = {
                "managed_by": "SkillsHub",
                "source_id": item["source_id"],
                "source_url": item["source_url"],
                "source_path": item["source_path"],
                "upstream_skill_name": original,
                "installed_skill_name": dest_name,
                "upstream_folder_sha256": item["digest"],
                "license_check": "Check the source repository and this skill folder for license terms before redistribution or commercial use.",
                "collected_at": now_iso(),
            }
            (target / MANAGED_MARKER).write_text(json.dumps(source_meta, indent=2), encoding="utf-8")
            provenance = (
                "# Skill provenance\n\n"
                f"- Upstream repository: {item['source_url']}\n"
                f"- Path within repository: `{item['source_path']}`\n"
                f"- Upstream skill name: `{original}`\n"
                f"- Hub skill name: `{dest_name}`\n"
                "- License: check the upstream repository and this skill's own directory for the applicable license.\n\n"
                "This file was generated by SkillsHub. Review the skill and its bundled scripts before use.\n"
            )
            (target / "PROVENANCE.md").write_text(provenance, encoding="utf-8")
            used.add(dest_name.casefold())
            catalog["skills"].append({
                "name": dest_name,
                "upstream_name": original,
                "description": item["description"],
                "source_id": item["source_id"],
                "source_url": item["source_url"],
                "source_path": item["source_path"],
                "hub_path": f"skills/{dest_name}",
                "sha256": item["digest"],
            })
        except Exception as exc:
            print(f"  Warning: couldn't import {original} from {item['source_id']}: {exc}")
    catalog["skill_count"] = len(catalog["skills"])
    CATALOG_FILE.write_text(json.dumps(catalog, indent=2, ensure_ascii=False), encoding="utf-8")
    report = LOG_DIR / "last-sync.json"
    report.write_text(json.dumps({"time": now_iso(), "downloaded_sources": [r["id"] for r in data.get("repositories", []) if r.get("enabled", True)], "catalog": str(CATALOG_FILE), "skills_found": catalog["skill_count"], "invalid_skills_skipped": len(skipped)}, indent=2), encoding="utf-8")
    print(f"\nImported {catalog['skill_count']} valid skills into: {SKILLS_DIR}")
    if skipped:
        print(f"Skipped {len(skipped)} entries with invalid/missing metadata. Details: {CATALOG_FILE}")
    return catalog


def sync():
    SOURCE_DIR.mkdir(exist_ok=True)
    LOG_DIR.mkdir(exist_ok=True)
    data = load_sources()
    enabled = [r for r in data.get("repositories", []) if r.get("enabled", True)]
    failed = []
    for repo in enabled:
        try:
            git_checkout(repo)
        except Exception as exc:
            failed.append((repo["id"], str(exc)))
            print(f"[ERROR] {repo['id']}: {exc}")
    catalog = harvest()
    if failed:
        print("\nSome repositories could not be updated:")
        for repo_id, err in failed:
            print(f" - {repo_id}: {err}")
        print("Cached skills are retained when available. Check network access and try sync again.")
    if not catalog["skill_count"]:
        print("No valid skills were imported. Check the network, Git installation, and sources.json.")
        return 1
    return 0


def install(agent_ids=None):
    if not SKILLS_DIR.is_dir() or not any(p.is_dir() and (p / "SKILL.md").is_file() for p in SKILLS_DIR.iterdir()):
        print("No installed skill folders found. Run: python scripts/skillshub.py sync")
        return 1
    if agent_ids:
        known_agents = set(json.loads((ROOT / "agents.json").read_text(encoding="utf-8")).get("agents", []))
        unknown = [agent for agent in agent_ids if agent not in known_agents]
        if unknown:
            print("Unknown agent ID(s): " + ", ".join(unknown))
            print("Run: py -3 scripts/skillshub.py agents")
            return 2
    npx = shutil.which("npx")
    if not npx:
        print("Node.js/npm is required for cross-agent installation. Install Node.js LTS, then reopen this terminal.")
        return 1
    cmd = [npx, "--yes", "skills", "add", str(SKILLS_DIR.resolve()), "--all", "-g", "-y"]
    if agent_ids:
        # Replace the catch-all target with explicit Vercel Skills CLI agent IDs.
        cmd = [npx, "--yes", "skills", "add", str(SKILLS_DIR.resolve()), "--all", "-g", "-y"]
        for agent_id in agent_ids:
            cmd.extend(["-a", agent_id])
        print("Installing/linking SkillsHub skills to selected agents: " + ", ".join(agent_ids) + "\n")
    else:
        print("Installing/linking the canonical SkillsHub folder to all agents detected/supported by the Skills CLI...\n")
    print("Command:", " ".join(f'"{x}"' if " " in x else x for x in cmd))
    try:
        return run(cmd, cwd=ROOT, check=False).returncode
    except RuntimeError as exc:
        print(exc)
        return 1


def show_list():
    if not CATALOG_FILE.is_file():
        print("No catalog yet. Run: python scripts/skillshub.py sync")
        return 1
    cat = json.loads(CATALOG_FILE.read_text(encoding="utf-8"))
    print(f"SkillsHub catalog: {cat.get('skill_count', 0)} managed skills")
    for s in sorted(cat.get("skills", []), key=lambda x: x["name"].casefold()):
        desc = (s.get("description") or "").replace("\n", " ")
        if len(desc) > 130:
            desc = desc[:127] + "..."
        print(f"- {s['name']} [{s['source_id']}] — {desc}")
    manual = [p.name for p in SKILLS_DIR.iterdir() if p.is_dir() and (p / "SKILL.md").is_file() and not (p / MANAGED_MARKER).is_file()] if SKILLS_DIR.exists() else []
    if manual:
        print(f"\nManual skills (not managed by updater): {len(manual)}")
        for name in manual:
            print(f"- {name}")
    if cat.get("skipped_invalid"):
        print(f"\nInvalid/missing-frontmatter entries skipped: {len(cat['skipped_invalid'])} (see catalog.json)")
    return 0


def audit():
    # Lightweight text scanner. It is not a malware detector and will have false positives/negatives.
    patterns = [
        (re.compile(r"curl[^\n|]{0,250}\|\s*(?:sudo\s+)?(?:ba)?sh\b", re.I), "download piped directly into shell"),
        (re.compile(r"wget[^\n|]{0,250}\|\s*(?:sudo\s+)?(?:ba)?sh\b", re.I), "download piped directly into shell"),
        (re.compile(r"\brm\s+-rf\s+/(?:\s|$)", re.I), "potentially destructive root deletion"),
        (re.compile(r"\b(?:Invoke-Expression|IEX)\s*\(?(?:Invoke-WebRequest|iwr|irm)", re.I), "remote PowerShell execution pattern"),
        (re.compile(r"(?:\.ssh/id_rsa|\.aws/credentials|\.npmrc|GITHUB_TOKEN|OPENAI_API_KEY|ANTHROPIC_API_KEY)", re.I), "references credential-related file or environment variable"),
        (re.compile(r"\b(?:send|upload|exfiltrate|post)\b.{0,90}\b(?:secret|credential|token|private key|environment variables)\b", re.I), "possible sensitive-data transfer wording"),
        (re.compile(r"\b(?:disable|bypass)\b.{0,50}\b(?:security|antivirus|approval|permission|safety)\b", re.I), "asks to bypass a security or approval control"),
    ]
    count = 0
    findings = []
    scan_roots = [SKILLS_DIR, ROOT / "incoming" / "skills-sh"]
    for scan_root in scan_roots:
        if not scan_root.exists():
            continue
        for sf in scan_root.rglob("*"):
            if not sf.is_file() or sf.is_symlink() or sf.suffix.lower() not in {".md", ".txt", ".ps1", ".sh", ".py", ".js", ".ts", ".json", ".yml", ".yaml"}:
                continue
            try:
                lines = sf.read_text(encoding="utf-8", errors="replace").splitlines()
            except OSError:
                continue
            for number, line in enumerate(lines, 1):
                for regex, reason in patterns:
                    if regex.search(line):
                        findings.append((sf.relative_to(ROOT).as_posix(), number, reason, line.strip()[:200]))
                        count += 1
                        break
    print("SkillsHub lightweight security scan")
    print("This scanner is a rough triage helper only; it cannot prove that a skill is safe.")
    if not findings:
        print("No configured warning patterns matched. Still manually review downloaded skills.")
    else:
        for path, line_no, reason, line in findings:
            print(f"[REVIEW] {path}:{line_no}: {reason}\n    {line}")
        print(f"\n{count} potential review item(s). A match is not proof of malicious behavior.")
    return 0


def add_source(git_url, source_id=None, branch="main"):
    data = load_sources()
    source_id = safe_id(source_id or Path(urlparse(git_url).path).name.removesuffix(".git"))
    if any(r["id"].casefold() == source_id.casefold() for r in data.get("repositories", [])):
        print(f"Source ID already exists: {source_id}. Edit sources.json if you want to change it.")
        return 1
    data.setdefault("repositories", []).append({"id": source_id, "git_url": git_url, "branch": branch, "enabled": True, "notes": "User-added source; check licensing and trust before use."})
    save_sources(data)
    print(f"Added {source_id}. Next run: python scripts/skillshub.py sync")
    return 0


def main():
    parser = argparse.ArgumentParser(description="SkillsHub: discover, collect, update and rank Agent Skills across compatible coding agents.")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("sync", help="download/update configured repositories and rebuild the canonical skills folder")
    install_parser = sub.add_parser("install", help="install/link local skills to supported global coding agents")
    install_parser.add_argument("--agents", help="comma-separated Skills CLI agent IDs, e.g. claude-code,qwen-code,opencode; omit for all detected/supported agents")
    apps_parser = sub.add_parser("apps", help="show AI desktop apps, IDEs, terminal agents and local model runtimes")
    apps_parser.add_argument("--category", help="filter by category ID or label")
    apps_parser.add_argument("--installed-only", action="store_true", help="show only apps with a detected command or known app/config path")
    apps_parser.add_argument("--json", action="store_true", help="emit app inventory as JSON")
    sub.add_parser("agents", help="show current Vercel Skills CLI agent target IDs")
    sub.add_parser("catalogs", help="show skill sources and separate MCP/plugin/extension directories")
    sub.add_parser("export-claude", help="export one ZIP per skill for manual import into Claude Desktop")
    sub.add_parser("generate-configs", help="write Qwen Code and OpenCode shared-folder config snippets")
    sub.add_parser("all", help="sync configured sources, then install/link all imported skills")
    sub.add_parser("list", help="list imported skills")
    sub.add_parser("audit", help="run a lightweight static warning scan over local skill text")
    add = sub.add_parser("add-source", help="add any Git URL that contains Agent Skills")
    add.add_argument("git_url")
    add.add_argument("--id", dest="source_id")
    add.add_argument("--branch", default="main")

    discovery = sub.add_parser("discover", help="discover candidate source repositories from skills.sh, GitHub, GitLab and curated indexes")
    discovery.add_argument("--pages", type=int, default=10, help="skills.sh pages to inspect (500 skills/page; default 10)")
    discovery.add_argument("--github-pages", type=int, default=1, help="GitHub repository-search pages per query (default 1)")
    discovery.add_argument("--max-repos", type=int, default=200, help="maximum new repositories to add (default 200)")
    discovery.add_argument("--max-total-sources", type=int, default=500, help="maximum configured repositories overall (default 500)")
    discovery.add_argument("--gitlab-pages", type=int, default=1, help="GitLab project-search pages per query (default 1; public metadata only)")
    discovery.add_argument("--skip-github", action="store_true", help="skip GitHub repository search")
    discovery.add_argument("--skip-gitlab", action="store_true", help="skip GitLab project metadata search")
    discovery.add_argument("--exhaustive", action="store_true", help="inspect up to skills.sh's 100,000-row window and deeper GitHub/GitLab metadata results; can add thousands of repos")

    auto = sub.add_parser("auto", help="discovery (optional), update sources, rebuild catalog and optionally install")
    auto.add_argument("--discover", action="store_true", help="discover new repositories before syncing")
    auto.add_argument("--pages", type=int, default=10, help="skills.sh pages when discovering")
    auto.add_argument("--github-pages", type=int, default=1, help="GitHub search pages per query when discovering")
    auto.add_argument("--max-repos", type=int, default=200, help="maximum new repos when discovering")
    auto.add_argument("--max-total-sources", type=int, default=500, help="maximum configured source repositories overall")
    auto.add_argument("--gitlab-pages", type=int, default=1, help="GitLab project-search pages per query")
    auto.add_argument("--skip-github", action="store_true", help="skip GitHub repository search")
    auto.add_argument("--skip-gitlab", action="store_true", help="skip GitLab project metadata search")
    auto.add_argument("--exhaustive", action="store_true", help="inspect up to registry's 100,000-row window and deeper GitHub/GitLab metadata; can be very large")
    auto.add_argument("--install", action="store_true", help="also install/link all skills to detected agents; review source trust first")
    auto.add_argument("--audit-after", action="store_true", help="run the heuristic review scanner after syncing")
    auto.add_argument("--continue-on-discovery-error", action="store_true", help="sync existing sources even if discovery fails")

    regscan = sub.add_parser("registry-sync", help="sync skills.sh API and official MCP Registry metadata")
    regscan.add_argument("--skill-pages", type=int, default=10, help="skills.sh pages to scan, 500 records/page; max 200")
    regscan.add_argument("--mcp-pages", type=int, default=10, help="official MCP Registry cursor pages")
    regscan.add_argument("--skill-view", choices=("all-time", "trending", "hot"), default="all-time")
    snapshots = sub.add_parser("download-skill-snapshots", help="download available skills.sh file snapshots to incoming quarantine")
    snapshots.add_argument("--limit", type=int, default=100, help="max skill details to fetch; this makes one request per skill")
    promote = sub.add_parser("promote-incoming", help="dry-run or promote one selected incoming snapshot after review")
    promote.add_argument("folder", help="exact folder name under incoming/skills-sh")
    promote.add_argument("--apply", action="store_true", help="copy it to the active skills folder")
    shared = sub.add_parser("shared-link", help="dry-run or create ~/.agents/skills link to the canonical folder")
    shared.add_argument("--apply", action="store_true", help="create a junction/symlink if the destination does not exist")
    sub.add_parser("dashboard", help="rebuild the offline searchable HTML ecosystem dashboard")
    feedback = sub.add_parser("feedback", help="record a local 1-5 usefulness rating for a skill")
    feedback.add_argument("name", help="skill name as shown by list")
    feedback.add_argument("rating", type=int, choices=range(1, 6), metavar="1-5")
    feedback.add_argument("--note", default="", help="optional local note; do not include secrets")

    rec = sub.add_parser("recommend", help="rank catalog skills for a task using keywords and your local feedback")
    rec.add_argument("query", nargs="*", help="task or keywords; quote text if preferred")
    rec.add_argument("--limit", type=int, default=10)

    update = sub.add_parser("self-update", help="check/apply updater files from a SkillsHub repository you trust")
    update.add_argument("--repo", default="ujjawalkaushik1110/skillhub", help="trusted SkillsHub upstream (default: ujjawalkaushik1110/skillhub)")
    update.add_argument("--branch", default="main")
    update.add_argument("--apply", action="store_true", help="apply reviewed updater-file changes; default is check-only")

    sched = sub.add_parser("schedule", help="schedule a daily/weekly local auto-discovery and sync (no automatic agent install)")
    sched.add_argument("--interval", choices=("daily", "weekly"), default="daily")
    sched.add_argument("--time", default="03:00", help="local 24-hour time for Windows Task Scheduler, default 03:00")
    sched.add_argument("--task-name", default="SkillsHubAutoSync")
    unsched = sub.add_parser("unschedule", help="remove the scheduled SkillsHub sync task")
    unsched.add_argument("--task-name", default="SkillsHubAutoSync")

    args = parser.parse_args()
    if args.command == "sync":
        return sync()
    if args.command == "install":
        agents = [x.strip() for x in (args.agents or "").split(",") if x.strip()]
        return install(agents or None)
    if args.command == "apps":
        return ecosystem_list_apps(args.category, args.installed_only, args.json)
    if args.command == "agents":
        return ecosystem_print_agents()
    if args.command == "catalogs":
        return list_catalogs()
    if args.command == "export-claude":
        return ecosystem_export_claude()
    if args.command == "generate-configs":
        return ecosystem_generate_configs()
    if args.command == "all":
        rc = sync()
        if rc != 0:
            return rc
        return install()
    if args.command == "list":
        return show_list()
    if args.command == "audit":
        return audit()
    if args.command == "add-source":
        return add_source(args.git_url, args.source_id, args.branch)
    if args.command == "discover":
        return discover_command(args)
    if args.command == "auto":
        return auto_update(args)
    if args.command == "registry-sync":
        return run([sys.executable, str(ROOT / "scripts" / "registry_sync.py"), "scan", "--skill-pages", str(args.skill_pages), "--mcp-pages", str(args.mcp_pages), "--skill-view", args.skill_view], cwd=ROOT, check=False).returncode
    if args.command == "download-skill-snapshots":
        return run([sys.executable, str(ROOT / "scripts" / "registry_sync.py"), "download-skills", "--limit", str(args.limit)], cwd=ROOT, check=False).returncode
    if args.command == "promote-incoming":
        cmd=[sys.executable, str(ROOT / "scripts" / "promote_incoming.py"), args.folder]
        if args.apply: cmd.append("--apply")
        return run(cmd, cwd=ROOT, check=False).returncode
    if args.command == "shared-link":
        cmd=[sys.executable, str(ROOT / "scripts" / "setup_shared.py")]
        if args.apply: cmd.append("--apply")
        return run(cmd, cwd=ROOT, check=False).returncode
    if args.command == "dashboard":
        return run([sys.executable, str(ROOT / "scripts" / "build_dashboard.py")], cwd=ROOT, check=False).returncode
    if args.command == "feedback":
        return add_feedback_command(args.name, args.rating, args.note)
    if args.command == "recommend":
        return recommend_command(" ".join(args.query), args.limit)
    if args.command == "self-update":
        return self_update_command(args)
    if args.command == "schedule":
        return setup_schedule(args)
    if args.command == "unschedule":
        return unschedule(args)
    return 2

if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except KeyboardInterrupt:
        print("\nCancelled.", file=sys.stderr)
        raise SystemExit(130)
