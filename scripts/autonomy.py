#!/usr/bin/env python3
"""Discovery, scheduled sync, safe opt-in self-update and local feedback ranking for SkillsHub.

Network discovery uses public registry/API metadata. Downloaded skill content is never executed.
The feedback model is a local, transparent ranking heuristic—not model training or autonomous RL.
"""
from __future__ import annotations
import json
import os
import hashlib
import re
import shutil
import subprocess
import sys
import tempfile
import time
import zipfile
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, quote
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
SOURCES_FILE = ROOT / "sources.json"
CATALOG_FILE = ROOT / "catalog.json"
SKILLS_DIR = ROOT / "skills"
LOG_DIR = ROOT / "logs"
FEEDBACK_FILE = ROOT / "feedback.json"
DISCOVERY_FILE = ROOT / "logs" / "discovery-report.json"
USER_AGENT = "SkillsHub/4.0 (+local-agent-skills-aggregator)"


def now_iso():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def safe_id(value: str) -> str:
    value = re.sub(r"[^a-zA-Z0-9._-]+", "-", value.strip()).strip("-._").lower()
    return value or "source"


def _http_bytes(url: str, *, accept="application/json", timeout=25, max_bytes=30 * 1024 * 1024):
    headers = {"User-Agent": USER_AGENT, "Accept": accept}
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token and "api.github.com/" in url:
        headers["Authorization"] = f"Bearer {token}"
    req = Request(url, headers=headers)
    try:
        with urlopen(req, timeout=timeout) as response:
            length = response.headers.get("Content-Length")
            if length and int(length) > max_bytes:
                raise RuntimeError(f"Download exceeds configured size limit ({length} bytes): {url}")
            body = response.read(max_bytes + 1)
            if len(body) > max_bytes:
                raise RuntimeError(f"Download exceeds configured size limit ({max_bytes} bytes): {url}")
            return body, dict(response.headers.items())
    except HTTPError as exc:
        detail = exc.read(500).decode("utf-8", "replace")
        if exc.code == 403 and "api.github.com" in url:
            raise RuntimeError(f"HTTP 403 / rate limit at {url}. Set GITHUB_TOKEN for a higher GitHub API limit. {detail}") from exc
        raise RuntimeError(f"HTTP {exc.code} from {url}: {detail}") from exc
    except URLError as exc:
        raise RuntimeError(f"Network request failed for {url}: {exc.reason}") from exc


def _get_json(url: str):
    raw, _ = _http_bytes(url, timeout=25, max_bytes=20 * 1024 * 1024)
    try:
        return json.loads(raw.decode("utf-8"))
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"Expected JSON from {url}, received invalid data") from exc


def _load_sources():
    return json.loads(SOURCES_FILE.read_text(encoding="utf-8"))


def _save_sources(data):
    tmp = SOURCES_FILE.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    tmp.replace(SOURCES_FILE)


def _github_repo(item):
    """Return owner/repo only when a registry item points to a GitHub repository."""
    source = str(item.get("source") or "").strip().strip("/")
    install_url = str(item.get("installUrl") or "").strip()
    if install_url.startswith("https://github.com/"):
        path = install_url.removeprefix("https://github.com/").strip("/")
        bits = path.split("/")
        if len(bits) >= 2 and bits[0] not in {"topics", "collections", "marketplace", "orgs", "users"}:
            repo_name = bits[1].removesuffix(".git")
            return (bits[0] + "/" + repo_name).lower()
    if re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", source):
        return source.lower()
    return None


def discover(args):
    """Find candidate repositories from skills.sh, curated indexes, GitHub and GitLab metadata."""
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    data = _load_sources()
    repos = data.setdefault("repositories", [])
    by_key = {r.get("git_url", "").lower().removesuffix(".git"): r for r in repos}
    discovered = {}
    errors = []
    registry_skills_seen = 0
    registry_pages = 200 if getattr(args, "exhaustive", False) else max(1, args.pages)
    total_cap = 5000 if getattr(args, "exhaustive", False) else max(1, args.max_total_sources)
    requested_new = 5000 if getattr(args, "exhaustive", False) else max(1, args.max_repos)
    max_new = min(requested_new, max(0, total_cap - len(repos)))
    if max_new == 0:
        print(f"Source limit reached: {len(repos)} configured repositories (cap {total_cap}). Raise --max-total-sources or use --exhaustive deliberately.")
        return 0

    # Skills.sh exposes a documented, paginated public directory API. This is one registry, not the whole internet.
    for page in range(registry_pages):
        url = "https://skills.sh/api/v1/skills?" + urlencode({"view": "all-time", "page": page, "per_page": 500})
        try:
            payload = _get_json(url)
        except Exception as exc:
            errors.append({"source": "skills.sh", "page": page, "error": str(exc)})
            print(f"[DISCOVERY WARNING] skills.sh page {page}: {exc}")
            break
        items = payload.get("data", []) if isinstance(payload, dict) else []
        registry_skills_seen += len(items)
        for item in items:
            if not isinstance(item, dict):
                continue
            repo = _github_repo(item)
            if not repo:
                continue
            full_url = f"https://github.com/{repo}.git"
            if full_url.lower() in by_key:
                continue
            discovered.setdefault(repo, {
                "id": safe_id(repo.replace("/", "-")),
                "git_url": full_url,
                "branch": "main",
                "enabled": True,
                "notes": "Discovered through skills.sh public registry; actual branch is verified during sync.",
                "discovered_via": "skills.sh",
            })
        pagination = payload.get("pagination", {}) if isinstance(payload, dict) else {}
        has_more = pagination.get("hasMore")
        if has_more is False or not items:
            break
        if len(discovered) >= max_new:
            break
        time.sleep(0.15)

    # Crawl configured GitHub-based curated indexes (for example awesome-agent-skills).
    # The catalog is untrusted input: harvested links are only candidates, and a repo is only
    # imported later if its files pass the Agent Skills metadata check.
    catalog_links_seen = 0
    for catalog in data.get("discovery_catalogs", []):
        catalog_url = str(catalog.get("url") or "")
        match = re.match(r"https?://github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)(?:/|$)", catalog_url)
        if not match or len(discovered) >= max_new:
            continue
        owner, repo_name = match.group(1), match.group(2)
        readme = None
        for branch in ("main", "master"):
            raw_url = f"https://raw.githubusercontent.com/{owner}/{repo_name}/{branch}/README.md"
            try:
                readme_bytes, _ = _http_bytes(raw_url, accept="text/plain", timeout=20, max_bytes=5 * 1024 * 1024)
                readme = readme_bytes.decode("utf-8", "replace")
                break
            except Exception:
                continue
        if not readme:
            continue
        linked_repos = re.findall(r"https?://github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)", readme, flags=re.I)
        for linked_owner, linked_repo in linked_repos:
            if linked_owner.casefold() in {"topics", "collections", "marketplace", "orgs", "users", "sponsors", "settings", "features", "site"}:
                continue
            # Avoid treating deep routes and README badges as different repositories.
            full_name = f"{linked_owner}/{linked_repo}"
            repo = full_name.lower()
            if repo_name.casefold() == linked_repo.casefold() and owner.casefold() == linked_owner.casefold():
                continue
            full_url = f"https://github.com/{full_name}.git"
            if full_url.lower().removesuffix(".git") in by_key:
                continue
            catalog_links_seen += 1
            discovered.setdefault(repo, {
                "id": safe_id(full_name.replace("/", "-")),
                "git_url": full_url,
                "branch": "main",
                "enabled": True,
                "notes": f"Candidate discovered from curated catalog {owner}/{repo_name}; check the upstream before use.",
                "discovered_via": f"catalog:{owner}/{repo_name}",
            })
            if len(discovered) >= max_new:
                break
        if len(discovered) >= max_new:
            break

    # GitLab public Projects API search. It searches project name, path and description,
    # not every file in every repository; imported content still must pass SKILL.md validation.
    gitlab_results = 0
    if not getattr(args, "skip_gitlab", False) and len(discovered) < max_new:
        gitlab_queries = ["agent skills", "SKILL.md", "claude skills", "codex skills", "gemini skills"]
        gitlab_pages = 10 if getattr(args, "exhaustive", False) else max(1, getattr(args, "gitlab_pages", 1))
        for query in gitlab_queries:
            for page in range(1, gitlab_pages + 1):
                url = "https://gitlab.com/api/v4/projects?" + urlencode({
                    "search": query, "visibility": "public", "simple": "true",
                    "order_by": "last_activity_at", "sort": "desc", "per_page": 100, "page": page,
                })
                try:
                    found = _get_json(url)
                except Exception as exc:
                    errors.append({"source": "gitlab-project-search", "query": query, "page": page, "error": str(exc)})
                    print(f"[DISCOVERY WARNING] GitLab search '{query}': {exc}")
                    break
                if not isinstance(found, list):
                    errors.append({"source": "gitlab-project-search", "query": query, "page": page, "error": "unexpected API response"})
                    break
                gitlab_results += len(found)
                for item in found:
                    if not isinstance(item, dict) or item.get("archived"):
                        continue
                    full_url = str(item.get("http_url_to_repo") or "").strip()
                    web_url = str(item.get("web_url") or "").strip()
                    if not full_url and web_url.startswith("https://gitlab.com/"):
                        full_url = web_url + ".git"
                    if not full_url.startswith("https://gitlab.com/"):
                        continue
                    key = full_url.lower().removesuffix(".git")
                    if key in by_key or any(x.get("git_url", "").lower().removesuffix(".git") == key for x in discovered.values()):
                        continue
                    path = str(item.get("path_with_namespace") or item.get("path") or web_url.rsplit("/", 1)[-1])
                    discovered.setdefault("gitlab:" + key, {
                        "id": safe_id("gitlab-" + path.replace("/", "-")),
                        "git_url": full_url,
                        "branch": item.get("default_branch") or "main",
                        "enabled": True,
                        "notes": "Candidate discovered via GitLab public Projects API metadata search; only valid SKILL.md folders are imported.",
                        "discovered_via": "gitlab-project-search",
                        "stars_at_discovery": item.get("star_count", 0),
                    })
                    if len(discovered) >= max_new:
                        break
                if len(found) < 100 or len(discovered) >= max_new:
                    break
                time.sleep(0.25)
            if len(discovered) >= max_new:
                break
    else:
        print("[INFO] GitLab project discovery skipped or source cap already reached.")

    # Broader repository metadata search. GitHub code search itself requires authentication;
    # repository search is a broader but incomplete discovery signal.
    github_results = 0
    if not getattr(args, "skip_github", False) and len(discovered) < max_new:
        queries = [
            '"SKILL.md" in:readme fork:false archived:false',
            'agent-skills in:name,description,readme fork:false archived:false',
            'awesome-agent-skills in:name,description,readme fork:false archived:false',
            'claude-skills in:name,description,readme fork:false archived:false',
            'codex-skills in:name,description,readme fork:false archived:false',
            'openclaw-skills in:name,description,readme fork:false archived:false',
            'gemini-cli-extension in:name,description,readme fork:false archived:false',
            'agent-skill in:name,description,readme fork:false archived:false',
            'topic:agent-skills fork:false archived:false',
            'topic:claude-skills fork:false archived:false',
            'topic:codex-skills fork:false archived:false',
            'topic:mcp-server fork:false archived:false',
        ]
        pages = 10 if getattr(args, "exhaustive", False) else max(1, args.github_pages)
        for query in queries:
            for page in range(1, pages + 1):
                url = "https://api.github.com/search/repositories?" + urlencode({
                    "q": query, "sort": "updated", "order": "desc", "per_page": 100, "page": page,
                })
                try:
                    payload = _get_json(url)
                except Exception as exc:
                    errors.append({"source": "github-repository-search", "query": query, "page": page, "error": str(exc)})
                    print(f"[DISCOVERY WARNING] GitHub search: {exc}")
                    break
                found = payload.get("items", []) if isinstance(payload, dict) else []
                github_results += len(found)
                for item in found:
                    full_name = str(item.get("full_name") or "").strip()
                    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", full_name):
                        continue
                    if item.get("fork") or item.get("archived"):
                        continue
                    repo = full_name.lower()
                    full_url = f"https://github.com/{full_name}.git"
                    if full_url.lower() in by_key:
                        continue
                    discovered.setdefault(repo, {
                        "id": safe_id(full_name.replace("/", "-")),
                        "git_url": full_url,
                        "branch": item.get("default_branch") or "main",
                        "enabled": True,
                        "notes": "Candidate discovered via GitHub repository search; imported only if valid SKILL.md folders are present.",
                        "discovered_via": "github-repository-search",
                        "stars_at_discovery": item.get("stargazers_count", 0),
                    })
                if not found or page * 100 >= payload.get("total_count", 0):
                    break
                if len(discovered) >= max_new:
                    break
                time.sleep(6.2 if not (os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")) else 2.1)
            if len(discovered) >= max_new:
                break
    else:
        print("[INFO] GitHub repository discovery skipped or source cap already reached.")

    # Deterministic ordering, and cap the number of additional clones the next sync can attempt.
    candidates = list(discovered.values())[:max_new]
    added = []
    existing_ids = {r.get("id", "").casefold() for r in repos}
    for repo in candidates:
        base_id = repo["id"]
        if base_id.casefold() in existing_ids:
            suffix = hashlib.sha256(repo["git_url"].encode("utf-8")).hexdigest()[:7]
            repo["id"] = safe_id(base_id + "-" + suffix)
        existing_ids.add(repo["id"].casefold())
        repos.append(repo)
        by_key[repo["git_url"].lower().removesuffix(".git")] = repo
        added.append({"id": repo["id"], "git_url": repo["git_url"], "via": repo.get("discovered_via")})
    _save_sources(data)
    report = {
        "time": now_iso(), "registry": "skills.sh API", "registry_skills_seen": registry_skills_seen,
        "curated_catalog_github_links_seen": catalog_links_seen,
        "github_repository_search_results_seen": github_results,
        "gitlab_project_search_results_seen": gitlab_results, "new_repositories_added": len(added),
        "source_cap": max_new, "exhaustive_mode": bool(getattr(args, "exhaustive", False)),
        "errors": errors, "added": added,
        "coverage_note": "Partial discovery only. skills.sh lists at most its documented 100,000-row serving window; GitHub repository search is not code search; GitLab discovery searches public project metadata only. None covers the entire internet.",
    }
    DISCOVERY_FILE.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"\nDiscovery complete: {registry_skills_seen:,} skills.sh rows inspected; {catalog_links_seen:,} curated-index GitHub links inspected; {github_results:,} GitHub repo results and {gitlab_results:,} GitLab project results inspected; {len(added):,} candidate repositories added to sources.json.")
    if errors:
        print(f"Some discovery calls failed ({len(errors)}). See logs/discovery-report.json.")
    print("Candidates are not assumed trustworthy. A repo is imported only if it contains a valid SKILL.md; run 'audit' and review licenses before installing skills into agents.")
    return 0 if registry_skills_seen or github_results or gitlab_results or catalog_links_seen or not errors else 1


def auto_update(args):
    """Discover optional new sources, sync cached sources, and optionally install across agents."""
    if args.discover:
        rc = discover(args)
        if rc and not args.continue_on_discovery_error:
            return rc
    script = ROOT / "scripts" / "skillshub.py"
    cmd = [sys.executable, str(script), "sync"]
    result = subprocess.run(cmd, cwd=ROOT)
    if result.returncode != 0:
        return result.returncode
    if args.audit_after:
        subprocess.run([sys.executable, str(script), "audit"], cwd=ROOT)
    if args.install:
        print("\n[INSTALL] Installing all imported skills into detected agents. Review the source set first; installation is opt-in.")
        return subprocess.run([sys.executable, str(script), "install"], cwd=ROOT).returncode
    print("\nSync complete. Newly discovered skills are downloaded into the hub, but are not installed into agents unless you pass --install.")
    return 0


def add_feedback(name: str, rating: int, note: str = ""):
    if not 1 <= rating <= 5:
        print("Rating must be an integer from 1 to 5.")
        return 2
    data = {"schema_version": 1, "updated_at": now_iso(), "ratings": []}
    if FEEDBACK_FILE.is_file():
        try:
            data = json.loads(FEEDBACK_FILE.read_text(encoding="utf-8"))
        except Exception:
            print("Warning: existing feedback file could not be parsed; starting a new one.")
    data.setdefault("ratings", []).append({"skill": name, "rating": rating, "note": note[:1000], "created_at": now_iso()})
    data["updated_at"] = now_iso()
    FEEDBACK_FILE.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Saved local feedback for '{name}' ({rating}/5). Recommendations will use it; the skill itself and the AI model are not retrained or changed.")
    return 0


def recommend(query: str, limit: int = 10):
    if not CATALOG_FILE.is_file():
        print("No catalog found. Run 'sync' or 'auto' first.")
        return 1
    catalog = json.loads(CATALOG_FILE.read_text(encoding="utf-8"))
    feedback = {"ratings": []}
    if FEEDBACK_FILE.is_file():
        try:
            feedback = json.loads(FEEDBACK_FILE.read_text(encoding="utf-8"))
        except Exception:
            pass
    by_name = {}
    for item in feedback.get("ratings", []):
        by_name.setdefault(str(item.get("skill", "")).casefold(), []).append(item)
    terms = [t for t in re.findall(r"[a-z0-9+#.-]+", query.casefold()) if len(t) > 1]
    ranked = []
    for skill in catalog.get("skills", []):
        name = str(skill.get("name", ""))
        desc = str(skill.get("description", ""))
        hay_name = set(re.findall(r"[a-z0-9+#.-]+", name.casefold()))
        hay_desc = set(re.findall(r"[a-z0-9+#.-]+", desc.casefold()))
        overlap_name = sum(1 for term in terms if term in hay_name)
        overlap_desc = sum(1 for term in terms if term in hay_desc)
        relevance = 4.0 * overlap_name + 1.0 * overlap_desc
        ratings = by_name.get(name.casefold(), [])
        # Bayesian shrinkage toward neutral 3/5 prevents a single rating from dominating.
        total = sum(int(r.get("rating", 3)) for r in ratings)
        smoothed = (total + 3.0 * 2) / (len(ratings) + 2)
        personalization = (smoothed - 3.0) * 1.2 + min(len(ratings), 10) * 0.05
        score = relevance + personalization
        if not terms:
            score = 1 + personalization
        ranked.append((score, relevance, smoothed if ratings else None, len(ratings), skill))
    ranked.sort(key=lambda x: (-x[0], -x[1], x[4].get("name", "").casefold()))
    if terms and not any(x[1] > 0 for x in ranked):
        print(f"No direct keyword match for '{query}'. Showing top-ranked skills by current local feedback and name.")
    print(f"Recommendations for: {query or '(highest locally rated)'}")
    for index, (score, relevance, avg, n, s) in enumerate(ranked[:max(1, limit)], 1):
        desc = str(s.get("description", "")).replace("\n", " ")
        if len(desc) > 150:
            desc = desc[:147] + "..."
        user_rating = f" | your avg {avg:.1f}/5 over {n} rating(s)" if n else " | no local ratings yet"
        print(f"{index:>2}. {s.get('name')} (score {score:.2f}{user_rating})\n    {desc}\n    Source: {s.get('source_url', '')} | Path: {s.get('hub_path', '')}")
    print("\nRanking is keyword relevance plus local explicit feedback; it is not autonomous model training.")
    return 0


def self_update(args):
    """Opt-in updater from the SkillsHub GitHub repository configured for this release."""
    repo = getattr(args, "repo", None) or "ujjawalkaushik1110/skillhub"
    branch = getattr(args, "branch", None) or "main"
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repo):
        print("--repo must be in OWNER/REPOSITORY format.")
        return 2
    url = f"https://api.github.com/repos/{repo}/zipball/{quote(branch, safe='') }"
    print(f"Checking SkillsHub updater from https://github.com/{repo} (branch {branch})")
    try:
        payload, _ = _http_bytes(url, accept="application/vnd.github+json, application/zip", timeout=45, max_bytes=30 * 1024 * 1024)
    except Exception as exc:
        print(f"Self-update check failed: {exc}")
        return 1
    with tempfile.TemporaryDirectory(prefix="skillshub-update-") as tmp:
        archive_path = Path(tmp) / "source.zip"
        archive_path.write_bytes(payload)
        stage = Path(tmp) / "unpacked"
        stage.mkdir()
        try:
            with zipfile.ZipFile(archive_path) as zf:
                infos = zf.infolist()
                if len(infos) > 5000:
                    raise RuntimeError("Update archive contains too many files; refused.")
                total_size = sum(i.file_size for i in infos)
                if total_size > 50 * 1024 * 1024:
                    raise RuntimeError("Unpacked update exceeds 50 MiB; refused.")
                for info in infos:
                    name = info.filename.replace("\\", "/")
                    parts = PurePosixPath(name).parts
                    if not parts or ".." in parts or PurePosixPath(name).is_absolute():
                        continue
                    # Extract to a temporary folder; do not materialize links or special files.
                    mode = (info.external_attr >> 16) & 0o170000
                    if mode and mode != 0o100000 and mode != 0o040000:
                        continue
                    zf.extract(info, stage)
        except Exception as exc:
            print(f"Downloaded update was not a valid safe ZIP: {exc}")
            return 1
        roots = [p for p in stage.iterdir() if p.is_dir()]
        if not roots:
            print("Repository archive did not contain a root folder.")
            return 1
        candidate_root = roots[0]
        allowed = [
            Path("scripts/skillshub.py"), Path("scripts/autonomy.py"), Path("scripts/ecosystem.py"),
            Path("START_HERE.bat"), Path("README.md"), Path("ECOSYSTEM_GUIDE.md"),
            Path("RULES_AND_EXTENSIONS_GUIDE.md"), Path("AI_APPS_CATALOG.md"), Path("SKILL_SOURCES_CATALOG.md"),
            Path("CHANGELOG.md"), Path("VERSION.txt"), Path("agents.json"), Path("app_catalog.json"), Path("mcp_catalogs.json"),
            Path("registry_catalog.json"), Path("integration_matrix.json"), Path("mcp_catalogs.json"),
            Path("AI_APPS_CATALOG.md"), Path("SKILL_SOURCES_CATALOG.md"), Path("DISCOVERY_STRATEGY.md"), Path("SECURITY_MODEL.md"),
            Path("dashboard.html"), Path("REGISTRY_AND_MARKETPLACE_DIRECTORY.md"), Path("AI_AGENT_INTEGRATION_MATRIX.md"), Path("scripts/registry_sync.py"), Path("scripts/setup_shared.py"),
            Path("scripts/build_dashboard.py"), Path("scripts/promote_incoming.py"), Path("tests/test_registry_sync.py"),
            Path("scripts/skillshub.py"), Path("scripts/autonomy.py"), Path("scripts/ecosystem.py"),
            Path("scripts/publish_to_github.ps1"), Path("PUBLISH_TO_GITHUB.bat"), Path("GITHUB_PUBLISHING.md"), Path("WINDOWS_PUBLISHER_FIX.md"),
            Path("CONTRIBUTING.md"), Path("SECURITY.md"), Path("REPOSITORY_METADATA.json"), Path(".gitattributes"),
            Path(".gitignore"), Path(".github/workflows/ci.yml"), Path("tests/test_publishing.py"),
            Path("START_HERE.bat"), Path("LICENSE.txt"),
        ]
        changes = []
        for rel in allowed:
            candidate = candidate_root / rel
            target = ROOT / rel
            if candidate.is_file():
                same = target.is_file() and candidate.read_bytes() == target.read_bytes()
                if not same:
                    changes.append(rel)
        if not changes:
            print("No eligible updater files differ (or upstream lacks the expected package structure).")
            return 0
        print("Files that differ from the trusted upstream:")
        for rel in changes:
            print(f"  - {rel.as_posix()}")
        print("Local sources.json, downloaded skills, feedback and logs are never overwritten by self-update.")
        if not args.apply:
            print("Check only. Re-run with --apply after reviewing the upstream repository and changes.")
            return 0
        backup_dir = ROOT / "backups" / ("self-update-" + datetime.now().strftime("%Y%m%d-%H%M%S"))
        backup_dir.mkdir(parents=True, exist_ok=True)
        for rel in changes:
            target = ROOT / rel
            source = candidate_root / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            if target.is_file():
                (backup_dir / rel).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(target, backup_dir / rel)
            tmp_target = target.with_suffix(target.suffix + ".new")
            shutil.copy2(source, tmp_target)
            tmp_target.replace(target)
        print(f"Applied {len(changes)} updater file(s). Backup: {backup_dir}")
        print("Please inspect the changes and run 'audit' and 'sync'. No remote code was executed during download.")
        return 0


def setup_schedule(args):
    """Register a daily/weekly sync task. It discovers and downloads, but never installs into agents."""
    if os.name != "nt":
        print("Automatic task creation is currently supported on Windows only.")
        print("On Linux/macOS, add this to cron or your scheduler:")
        script_path = ROOT / "scripts" / "skillshub.py"
        log_path = ROOT / "logs" / "scheduled.log"
        registry_script = ROOT / "scripts" / "registry_sync.py"
        dashboard_script = ROOT / "scripts" / "build_dashboard.py"
        print(f'  0 3 * * * "{sys.executable}" "{registry_script}" scan --skill-pages 5 --mcp-pages 5 >> "{log_path}" 2>&1 && "{sys.executable}" "{script_path}" auto --discover --pages 5 --max-repos 100 --max-total-sources 500 --github-pages 1 --gitlab-pages 1 --continue-on-discovery-error >> "{log_path}" 2>&1 && "{sys.executable}" "{dashboard_script}" >> "{log_path}" 2>&1')
        return 2
    bat = ROOT / "RUN_AUTO_UPDATE.bat"
    py = sys.executable
    script = ROOT / "scripts" / "skillshub.py"
    log_path = ROOT / "logs" / "scheduled.log"
    registry_script = ROOT / "scripts" / "registry_sync.py"
    dashboard_script = ROOT / "scripts" / "build_dashboard.py"
    bat.write_text(
        "@echo off\r\n"
        f'cd /d "{ROOT}"\r\n'
        f'"{py}" "{registry_script}" scan --skill-pages 5 --mcp-pages 5 >> "{log_path}" 2>&1\r\n'
        f'"{py}" "{script}" auto --discover --pages 5 --max-repos 100 --max-total-sources 500 --github-pages 1 --gitlab-pages 1 --continue-on-discovery-error >> "{log_path}" 2>&1\r\n'
        f'"{py}" "{dashboard_script}" >> "{log_path}" 2>&1\r\n',
        encoding="utf-8",
    )
    task_name = args.task_name
    tr = f'"{bat}"'
    schedule_flag = "DAILY" if args.interval == "daily" else "WEEKLY"
    cmd = ["schtasks", "/Create", "/F", "/SC", schedule_flag, "/ST", args.time, "/TN", task_name, "/TR", tr]
    try:
        result = subprocess.run(cmd, cwd=ROOT, text=True, capture_output=True)
    except FileNotFoundError:
        print("schtasks.exe was not found; run this on Windows or use Task Scheduler manually.")
        return 1
    if result.returncode:
        print(result.stdout)
        print(result.stderr)
        print("Task creation failed. Try opening a normal terminal with access to Task Scheduler.")
        return result.returncode
    print(result.stdout.strip() or f"Scheduled task '{task_name}' created.")
    print(f"It syncs skills.sh/MCP metadata, discovers repositories, syncs the collection and rebuilds the local dashboard on a {args.interval} schedule at {args.time}. It does NOT install discoveries into agents.")
    print(f"Log: {ROOT / 'logs' / 'scheduled.log'}")
    return 0


def unschedule(args):
    if os.name != "nt":
        print("Automatic task removal is currently supported on Windows only.")
        return 2
    cmd = ["schtasks", "/Delete", "/F", "/TN", args.task_name]
    result = subprocess.run(cmd, cwd=ROOT, text=True, capture_output=True)
    print(result.stdout.strip())
    if result.stderr.strip():
        print(result.stderr.strip())
    return result.returncode
