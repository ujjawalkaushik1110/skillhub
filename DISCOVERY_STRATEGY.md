# Discovery Strategy and Coverage Model

SkillsHub 4.0 uses several independent discovery channels. Each channel has distinct limits; none represents the entire internet.

## Channels

1. **skills.sh API** — documented paginated `/api/v1/skills` feed, all-time/trending/hot views, curated list, per-skill file-tree/detail endpoints and a separate audit endpoint. `registry_sync.py scan` stores registry snapshots. `download-skills` retrieves published file snapshots into `incoming/skills-sh/` quarantine.
2. **GitHub repository search** — searches repository names, descriptions and README metadata for SKILL.md and Agent Skills terms. It is not full source-code search. Add `GITHUB_TOKEN` or `GH_TOKEN` locally to raise API limits.
3. **GitLab public Projects API** — searches public project metadata for Agent Skills-related terms. Unauthenticated queries only discover project metadata, not code contents; this is not full code search.
4. **Curated GitHub indexes** — SkillsHub fetches their README files and extracts repository links as candidates. It does not assume the links are skills.
5. **Configured repositories** — shallow-clones registered repositories and imports only folders with valid SKILL.md frontmatter.
6. **Official MCP Registry** — cursor-paginates latest-version metadata from the official registry API. This only builds an MCP metadata index; it does not install servers.
7. **Additional directories** — SkillCellar, Agent Plugins Directory, MetaHub, HOL Registry, KitScout, Skills Playground, Harness Hub, Ext Ops Panel, Glama, Smithery, PulseMCP, mcp.so and other catalogs are catalogued for manual or future adapter integration. These are directory signals, not proof of trust or compatibility. Do not treat web-indexed content as verified.

## Commands

```powershell
# Standard broad discovery and repository sync
py -3 .\scripts\skillshub.py auto --discover --pages 20 --github-pages 1 --gitlab-pages 1 --max-repos 250 --max-total-sources 1000 --audit-after

# Deep scan of the documented skills.sh serving window (up to 100,000 rows),
# plus deeper GitHub/GitLab project metadata searches. This can add many repositories.
py -3 .\scripts\skillshub.py discover --exhaustive --max-total-sources 5000

# Sync machine-readable skills.sh + official MCP registry snapshots
py -3 .\scripts\skillshub.py registry-sync --skill-pages 20 --mcp-pages 20

# Download up to 100 published skills.sh file snapshots into quarantine
py -3 .\scripts\skillshub.py download-skill-snapshots --limit 100

# Rebuild the offline web dashboard
py -3 .\scripts\skillshub.py dashboard
```

## Skills.sh snapshot downloads

The API can return a file tree (including SKILL.md and supporting text files) for some records. Those snapshots are placed under `incoming/skills-sh/`, not directly into the active skills library. Some records have no public snapshot. The downloader imposes path-traversal checks and text size limits; it skips unsafe paths and binary files. A snapshot is not a license grant or safety certification.

To promote one reviewed incoming folder, first run `audit`, inspect its license and files, then dry-run and explicitly apply:

```powershell
py -3 .\scripts\skillshub.py audit
py -3 .\scripts\skillshub.py promote-incoming OWNER-REPO-SKILL
py -3 .\scripts\skillshub.py promote-incoming OWNER-REPO-SKILL --apply
```

## How to expand discovery further

- Add a Git repository from GitHub, GitLab, Codeberg, Gitea or another host with `add-source` if it contains Agent Skills or useful skill collections. The automatic metadata crawler currently covers GitHub and GitLab; other hosts are manually added or linked from indexes.
- Add GitHub curated indexes to `sources.json` `discovery_catalogs`; the discovery process reads README links from GitHub repositories.
- Add new first-party registry APIs to `registry_catalog.json` only after reviewing their documented API and terms. Implement a dedicated bounded adapter instead of scraping pages blindly.
- For non-GitHub git servers, use `add-source` with HTTPS/SSH clone URLs where your credentials and licenses permit.
- For private registries, keep credentials in environment variables or a system secret store. Do not write tokens into JSON files or share logs containing tokens.

## Coverage metrics

`logs/discovery-report.json`, `registries/skills-sh.json`, and `registries/mcp-official-registry.json` record how many entries/pages were returned and what failed. `catalog.json` records imported SKILL.md folders. Counts from different registries should not be summed blindly: they overlap and may describe the same skill or a plugin/MCP tool rather than a standalone skill.
