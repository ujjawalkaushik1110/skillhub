#!/usr/bin/env python3
"""Sync public Agent Skill and MCP registry metadata into local JSON snapshots.

This module only retrieves metadata and published text skill snapshots. It never executes
retrieved code, installs MCP servers, grants OAuth scopes, or enables extensions.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import os
import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, quote
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
REG_DIR = ROOT / "registries"
INCOMING = ROOT / "incoming" / "skills-sh"
UA = "SkillsHub/4.0 (public-registry-metadata-sync)"
MAX_BODY = 12 * 1024 * 1024

def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")

def request_json(url: str, timeout: int = 30):
    headers = {"User-Agent": UA, "Accept": "application/json"}
    # skills.sh supports Vercel OIDC for applications running on Vercel. A local token is
    # optional and may be short-lived; never prompt for or store credentials here.
    token = os.environ.get("VERCEL_OIDC_TOKEN")
    if token and "skills.sh/api/" in url:
        headers["Authorization"] = f"Bearer {token}"
    req = Request(url, headers=headers)
    try:
        with urlopen(req, timeout=timeout) as res:
            raw = res.read(MAX_BODY + 1)
            if len(raw) > MAX_BODY:
                raise RuntimeError(f"Response exceeded {MAX_BODY} bytes: {url}")
            return json.loads(raw.decode("utf-8")), dict(res.headers.items())
    except HTTPError as exc:
        body = exc.read(600).decode("utf-8", "replace")
        raise RuntimeError(f"HTTP {exc.code} for {url}: {body}") from exc
    except URLError as exc:
        raise RuntimeError(f"Network error for {url}: {exc.reason}") from exc
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"Invalid JSON response from {url}") from exc

def write_json(path: Path, payload):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    tmp.replace(path)

def sync_skills_sh(pages: int = 10, per_page: int = 500, view: str = "all-time"):
    """Read the skills.sh documented paginated API; maximum registry serving window is 100k."""
    if not 1 <= per_page <= 500:
        raise ValueError("per_page must be between 1 and 500")
    page_cap = min(max(1, pages), 200)
    items, errors, page_stats = [], [], []
    for page in range(page_cap):
        url = "https://skills.sh/api/v1/skills?" + urlencode({"view": view, "page": page, "per_page": per_page})
        try:
            payload, headers = request_json(url)
        except Exception as exc:
            errors.append({"page": page, "error": str(exc)})
            break
        batch = payload.get("data", []) if isinstance(payload, dict) else []
        if not isinstance(batch, list): batch = []
        items.extend(x for x in batch if isinstance(x, dict))
        pagination = payload.get("pagination", {}) if isinstance(payload, dict) else {}
        page_stats.append({"page": page, "returned": len(batch), "has_more": pagination.get("hasMore")})
        print(f"[skills.sh] page {page + 1}/{page_cap}: {len(batch)} skills")
        if pagination.get("hasMore") is False or not batch:
            break
        time.sleep(0.15)
    # Deduplicate by stable API id, retaining the latest observed row.
    by_id = {}
    for item in items:
        key = str(item.get("id") or (item.get("source", "") + "/" + item.get("slug", "")))
        if key: by_id[key] = item
    result = {
        "registry": "skills.sh", "api": "https://skills.sh/api/v1/skills", "view": view,
        "synced_at": now(), "rows": len(by_id), "pages_requested": page_cap,
        "page_stats": page_stats, "errors": errors,
        "coverage_note": "skills.sh documents a maximum 100,000-row serving window for the unfiltered all-time list. This is one registry, not every skill on the internet.",
        "skills": list(by_id.values()),
    }
    write_json(REG_DIR / "skills-sh.json", result)
    try:
        curated, _ = request_json("https://skills.sh/api/v1/skills/curated")
        write_json(REG_DIR / "skills-sh-curated.json", {"synced_at": now(), "payload": curated})
        result["curated_owners"] = len(curated.get("data", [])) if isinstance(curated, dict) else None
    except Exception as exc:
        result["curated_error"] = str(exc)
    print(f"Saved {result['rows']:,} unique skills.sh registry rows to registries/skills-sh.json")
    if errors: print(f"Registry sync had {len(errors)} error(s). See the saved report.")
    return result

def sync_mcp_registry(max_pages: int = 10, page_limit: int = 100):
    """Read only latest-version metadata from the official MCP Registry using cursor pagination."""
    if not 1 <= page_limit <= 500: raise ValueError("page_limit must be 1..500")
    servers, errors, pages = [], [], []
    cursor = None
    for page in range(min(max(1, max_pages), 500)):
        params = {"version": "latest", "limit": page_limit}
        if cursor: params["cursor"] = cursor
        url = "https://registry.modelcontextprotocol.io/v0.1/servers?" + urlencode(params)
        try:
            payload, _ = request_json(url)
        except Exception as exc:
            errors.append({"page": page, "error": str(exc)})
            break
        batch = payload.get("servers", []) if isinstance(payload, dict) else []
        if not isinstance(batch, list): batch = []
        servers.extend(x for x in batch if isinstance(x, dict))
        meta = payload.get("metadata", {}) if isinstance(payload, dict) else {}
        next_cursor = meta.get("nextCursor") or meta.get("next_cursor") or payload.get("nextCursor") or payload.get("next_cursor")
        pages.append({"page": page, "returned": len(batch), "has_next": bool(next_cursor)})
        print(f"[MCP Registry] page {page + 1}: {len(batch)} server versions")
        if not next_cursor or not batch: break
        cursor = next_cursor
        time.sleep(0.15)
    # Keep latest only, but preserve multiple servers as returned by version=latest.
    unique = {}
    for entry in servers:
        server = entry.get("server", entry)
        name = server.get("name") if isinstance(server, dict) else None
        if name: unique[name] = entry
    result = {
        "registry": "Official Model Context Protocol Registry", "api": "https://registry.modelcontextprotocol.io/v0.1/servers",
        "synced_at": now(), "server_count": len(unique), "pages": pages, "errors": errors,
        "notice": "Metadata only. No MCP server package was installed or executed. Check registry status and each server's transport, permissions, auth, publisher and source.",
        "servers": list(unique.values()),
    }
    write_json(REG_DIR / "mcp-official-registry.json", result)
    print(f"Saved {result['server_count']:,} latest server metadata rows to registries/mcp-official-registry.json")
    return result

def safe_rel_path(value: str) -> Path | None:
    """Reject absolute, traversal, drive, UNC, and hidden VCS paths."""
    value = str(value or "").replace("\\", "/")
    p = PurePosixPath(value)
    if not value or p.is_absolute() or ".." in p.parts or "." in p.parts or not p.parts:
        return None
    if re.match(r"^[A-Za-z]:", value) or value.startswith("//"):
        return None
    if any(part in {".git", ".hg", ".svn", "node_modules"} for part in p.parts):
        return None
    return Path(*p.parts)

def download_skills_sh_snapshots(limit: int = 100, delay: float = 0.25):
    """Download available full-file snapshots into quarantine; never promote to active skills."""
    index_path = REG_DIR / "skills-sh.json"
    if not index_path.exists():
        raise RuntimeError("Run registry-sync first to create registries/skills-sh.json")
    index = json.loads(index_path.read_text(encoding="utf-8"))
    skills = index.get("skills", [])
    if limit < 1: raise ValueError("limit must be >= 1")
    chosen = skills[:limit]
    INCOMING.mkdir(parents=True, exist_ok=True)
    downloaded, no_snapshot, failed, skipped = [], [], [], []
    for i, item in enumerate(chosen, 1):
        sid = str(item.get("id") or "")
        if not sid or len(sid.split("/")) < 3:
            skipped.append({"id": sid, "reason": "unexpected skill id"}); continue
        detail_url = "https://skills.sh/api/v1/skills/" + quote(sid, safe="/")
        try:
            detail, _ = request_json(detail_url)
            files = detail.get("files") if isinstance(detail, dict) else None
            if not isinstance(files, list) or not files:
                no_snapshot.append(sid); continue
            folder_key = re.sub(r"[^a-zA-Z0-9._-]+", "-", sid).strip("-.")[:100]
            dest = INCOMING / folder_key
            dest.mkdir(parents=True, exist_ok=True)
            file_count = 0
            for f in files:
                if not isinstance(f, dict): continue
                rel = safe_rel_path(f.get("path"))
                contents = f.get("contents")
                if rel is None or not isinstance(contents, str):
                    skipped.append({"id": sid, "path": f.get("path"), "reason": "unsafe path or non-text file"}); continue
                target = dest / rel
                target.parent.mkdir(parents=True, exist_ok=True)
                # Keep snapshot text files only. Never unpack binary blobs or run content.
                if len(contents.encode("utf-8")) > 2 * 1024 * 1024:
                    skipped.append({"id": sid, "path": str(rel), "reason": "file exceeds 2 MiB text cap"}); continue
                target.write_text(contents, encoding="utf-8")
                file_count += 1
            skill_md = dest / "SKILL.md"
            if not skill_md.exists():
                # Some source packages use lowercase or nested paths; preserve but do not certify.
                nested = list(dest.rglob("SKILL.md"))
                if len(nested) == 1: skill_md = nested[0]
            if not skill_md.exists():
                no_snapshot.append(sid); continue
            meta = {"id":sid,"registry":"skills.sh","source":detail.get("source"),"synced_at":now(),"hash":detail.get("hash"),"files_written":file_count,"status":"quarantined-review-required"}
            write_json(dest / "SKILLSHUB_INCOMING.json", meta)
            downloaded.append({"id":sid,"path":str(dest.relative_to(ROOT)),"files":file_count})
            print(f"[{i}/{len(chosen)}] snapshot downloaded: {sid}")
        except Exception as exc:
            failed.append({"id":sid,"error":str(exc)})
            print(f"[{i}/{len(chosen)}] failed: {sid}: {exc}")
        time.sleep(max(0.0, delay))
    report = {"synced_at":now(),"requested":len(chosen),"downloaded":downloaded,"no_snapshot":no_snapshot,"failed":failed,"skipped":skipped,
              "notice":"All snapshot downloads remain in incoming/skills-sh quarantine. They are not installed into agent directories or run automatically. Review license, provenance, files and security before importing."}
    write_json(ROOT / "logs" / "skills-sh-snapshot-download.json", report)
    print(f"\nQuarantine download complete: {len(downloaded)} downloaded; {len(no_snapshot)} without published snapshots; {len(failed)} failed.")
    print(f"Review folder: {INCOMING}")
    return report

def main():
    parser=argparse.ArgumentParser(description="SkillsHub public skill/MCP registry metadata sync and safe snapshot quarantine")
    sub=parser.add_subparsers(dest="cmd",required=True)
    scan=sub.add_parser("scan",help="sync skills.sh and official MCP registry metadata")
    scan.add_argument("--skill-pages",type=int,default=10,help="skills.sh API pages; 500 rows/page; max 200")
    scan.add_argument("--mcp-pages",type=int,default=10,help="official MCP registry cursor pages")
    scan.add_argument("--skill-view",choices=["all-time","trending","hot"],default="all-time")
    dl=sub.add_parser("download-skills",help="download published skills.sh file snapshots into quarantine")
    dl.add_argument("--limit",type=int,default=100,help="maximum skill records to fetch; each record makes a network request")
    dl.add_argument("--delay",type=float,default=0.25,help="seconds between requests")
    args=parser.parse_args()
    if args.cmd=="scan":
        a=sync_skills_sh(args.skill_pages,500,args.skill_view)
        b=sync_mcp_registry(args.mcp_pages,100)
        return 0 if not (a.get("errors") and b.get("errors")) else 1
    if args.cmd=="download-skills":
        download_skills_sh_snapshots(args.limit,args.delay); return 0
    return 2

if __name__=="__main__":
    try: raise SystemExit(main())
    except KeyboardInterrupt:
        print("\nCancelled. Partial metadata files remain valid.",file=sys.stderr); raise SystemExit(130)
    except Exception as exc:
        print(f"Error: {exc}",file=sys.stderr); raise SystemExit(1)
