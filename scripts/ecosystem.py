#!/usr/bin/env python3
"""Inventory and helper functions for the SkillsHub AI app ecosystem."""
from __future__ import annotations
import json
import os
import shutil
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
APP_FILE = ROOT / "app_catalog.json"
AGENT_FILE = ROOT / "agents.json"
SKILLS_DIR = ROOT / "skills"
EXPORT_DIR = ROOT / "exports" / "claude-desktop"
INTEGRATIONS_DIR = ROOT / "integrations"


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def list_apps(category=None, installed_only=False, as_json=False):
    catalog = load_json(APP_FILE)
    entries = []
    for group in catalog.get("categories", []):
        if category and category.casefold() not in {group.get("id", "").casefold(), group.get("label", "").casefold()}:
            continue
        for app in group.get("apps", []):
            item = dict(app)
            item["category"] = group.get("label", group.get("id"))
            item["detected"] = detect_app(app)
            if installed_only and not item["detected"]:
                continue
            entries.append(item)
    if as_json:
        print(json.dumps(entries, indent=2, ensure_ascii=False))
        return 0
    print(f"SkillsHub AI ecosystem inventory — {len(entries)} entries")
    print("Detected means a known CLI executable or common Windows app path was found; it is not a full installation/version validation.\n")
    for group in catalog.get("categories", []):
        if category and category.casefold() not in {group.get("id", "").casefold(), group.get("label", "").casefold()}:
            continue
        rows = [x for x in entries if x["category"] == group.get("label", group.get("id"))]
        if not rows:
            continue
        print(f"\n## {group.get('label')}")
        for app in rows:
            status = "[DETECTED]" if app["detected"] else "[not detected]"
            target = f" | Skills CLI target: {app['agent_id']}" if app.get("agent_id") else ""
            print(f"- {status} {app['name']}{target} | {app['integration']}")
            print(f"  Install: {app.get('install','')} | Docs: {app.get('docs','')}")
            if app.get("notes"):
                print(f"  {app['notes']}")
    return 0


def detect_app(app):
    agent_id = app.get("agent_id")
    binary_map = {
        "claude-code": ["claude"], "codex": ["codex"], "qwen-code": ["qwen"],
        "gemini-cli": ["gemini"], "opencode": ["opencode"], "goose": ["goose"],
        "mistral-vibe": ["vibe"], "kimi-code-cli": ["kimi"], "kiro-cli": ["kiro"],
        "warp": ["warp"], "openhands": ["openhands"], "aider-desk": ["aider-desk"],
        "devin": ["devin"], "crush": ["crush"], "pi": ["pi"],
        "amazon-q-developer-cli": ["q"], "open-interpreter": ["interpreter"],
        "junie": ["junie"], "hugging-face-hub": ["hf"],
        "plandex": ["plandex"], "mentat": ["mentat"], "sourcegraph-cody": ["cody"],
        "google-jules": [], "claude-code-web": [], "codex-cloud": [],
    }
    if any(shutil.which(x) for x in binary_map.get(agent_id, [])):
        return True
    name = app.get("name", "").casefold()
    home = Path.home()
    local = Path(os.environ.get("LOCALAPPDATA", str(home / "AppData/Local")))
    program_paths = {
        "claude desktop / claude app": [local / "Programs/Claude/Claude.exe", Path("C:/Program Files/Claude/Claude.exe")],
        "chatgpt desktop": [local / "Programs/ChatGPT/ChatGPT.exe", local / "Programs/ChatGPT.exe"],
        "cursor": [local / "Programs/Cursor/Cursor.exe", local / "Programs/cursor/Cursor.exe"],
        "windsurf": [local / "Programs/Windsurf/Windsurf.exe"],
        "zed": [local / "Programs/Zed/Zed.exe"],
        "google antigravity": [local / "Programs/Antigravity/Antigravity.exe"],
    }
    for key, paths in program_paths.items():
        if name == key and any(p.exists() for p in paths):
            return True
    # Common app data/config directories are weak presence signals, not proof the app launches.
    marker_paths = {
        "claude code": [home / ".claude"], "qwen code": [home / ".qwen"],
        "gemini cli": [home / ".gemini"], "opencode": [home / ".config/opencode"],
        "cursor": [home / ".cursor"], "windsurf": [home / ".codeium/windsurf"],
        "goose cli": [home / ".config/goose"], "roo code (vs code extension)": [home / ".roo"],
        "kilo code (ide / cli)": [home / ".kilo"],
        "jetbrains ide + junie": [home / ".junie"], "kiro ide": [home / ".kiro"],
    }
    return any(p.exists() for p in marker_paths.get(name, []))


def print_agents():
    data = load_json(AGENT_FILE)
    print(f"Skills CLI agent target snapshot: {len(data['agents'])} targets (checked {data.get('checked_on')})")
    print("Use one or more exact --agent IDs with: py -3 scripts/skillshub.py install --agents claude-code,qwen-code,opencode")
    print("\n".join(data["agents"]))
    print(f"\nReference: {data.get('source_url')}")
    return 0


def export_claude_desktop():
    """Build one importable ZIP per skill; does not upload anything to Claude."""
    if not SKILLS_DIR.is_dir():
        print("No skills directory found.")
        return 1
    EXPORT_DIR.mkdir(parents=True, exist_ok=True)
    exported, skipped = [], []
    for folder in sorted(SKILLS_DIR.iterdir()):
        sf = folder / "SKILL.md"
        if not folder.is_dir() or not sf.is_file():
            continue
        dest = EXPORT_DIR / f"{folder.name}.zip"
        with zipfile.ZipFile(dest, "w", zipfile.ZIP_DEFLATED) as zf:
            for path in folder.rglob("*"):
                if path.is_symlink() or not path.is_file() or ".git" in path.parts:
                    continue
                if path.name in {".skillshub-managed.json", "PROVENANCE.md"}:
                    continue
                zf.write(path, Path(folder.name) / path.relative_to(folder))
        exported.append(dest.name)
    (EXPORT_DIR / "IMPORT_GUIDE.txt").write_text(
        "Claude Desktop / Claude App skill import\n\n"
        "SkillsHub exported one ZIP per skill. In Claude, open Customize > Skills > + > Create skill > Upload a skill, then select one ZIP.\n"
        "This is a manual account action; SkillsHub does not sign in to Claude, upload, or toggle skills.\n"
        "Review every skill and its license/security before uploading.\n",
        encoding="utf-8",
    )
    print(f"Exported {len(exported)} skill ZIP files to: {EXPORT_DIR}")
    print("Import one ZIP at a time in Claude: Customize > Skills > + > Create skill > Upload a skill.")
    return 0


def generate_configs():
    """Write copy/paste config snippets pointing native agents at the canonical hub."""
    INTEGRATIONS_DIR.mkdir(exist_ok=True)
    skills_path = str(SKILLS_DIR.resolve()).replace("\\", "/")
    # Qwen supports a custom skills.directories array; user merges this key into settings.json.
    qwen = {"skills": {"directories": [skills_path]}}
    (INTEGRATIONS_DIR / "qwen-settings-snippet.json").write_text(json.dumps(qwen, indent=2), encoding="utf-8")
    # OpenCode supports additional local directories through its `skills` config property.
    opencode = {"$schema": "https://opencode.ai/config.json", "skills": [skills_path]}
    (INTEGRATIONS_DIR / "opencode.jsonc-snippet.json").write_text(json.dumps(opencode, indent=2), encoding="utf-8")
    (INTEGRATIONS_DIR / "SHARED_SKILLS_PATH.txt").write_text(
        f"Canonical SkillsHub folder:\n{SKILLS_DIR.resolve()}\n\n"
        "Native configurable directory targets:\n"
        "- Qwen Code: merge qwen-settings-snippet.json into ~/.qwen/settings.json under the skills key.\n"
        "- OpenCode: merge the skills array from opencode.jsonc-snippet.json into opencode.json/jsonc.\n"
        "- Gemini CLI: use ~/.agents/skills or /skills link <path> (or use the Skills CLI installer).\n"
        "- Other supported agents: use `py -3 scripts/skillshub.py install --agents <id1,id2>`; the Vercel Skills CLI manages each agent's native path.\n",
        encoding="utf-8",
    )
    print(f"Generated integration templates in: {INTEGRATIONS_DIR}")
    print("No existing app settings were modified. Merge the snippets manually after backing up your settings.")
    return 0
