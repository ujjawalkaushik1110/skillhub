# SkillsHub Autonomous v4.1.4 — one hub for skills, coding agents and AI ecosystem tools

SkillsHub is a Windows-friendly, local aggregator and integration manager for public Agent Skills and related AI coding ecosystems. It expands v3 with a substantially broader source network, live registry metadata sync, GitHub index crawling, additional first-party skill collections, a wider AI app inventory, marketplace directories, quarantined registry snapshots, and a local searchable dashboard.

**It is not a pre-downloaded archive of every skill or every AI application.** It discovers public sources when you run it on your PC and downloads repositories within the limits you choose. There is no authoritative index of the whole internet, and private/unindexed/non-GitHub content cannot be enumerated.

## Main additions in v4.1

- **Wider skill sources:** 51 configured Git repositories and 58 official/community indexes, including `google/skills`, `huggingface/skills`, Trail of Bits curated skills, K-Dense scientific skills, n-skills and curated registry indexes. See `SKILL_SOURCES_CATALOG.md`.
- **Separate registries:** 56 skill registries, MCP registries, plugin/extension directories and automation catalogs. Two machine-readable APIs are synchronized: skills.sh and the official MCP Registry. Most other directories are cataloged links because they do not publish a general bulk-download API.
- **AI app ecosystem:** 209 entries across 20 categories, including terminal coding agents, desktop assistants, IDEs, code-review products, model API providers, chat clients, skill package managers, AI app builders, browser/computer-use frameworks, creative/video/voice/music tools, agent SDKs, memory systems, MCP infrastructure, model runtimes and workflow builders. See `AI_APPS_CATALOG.md`.
- **Skills CLI adapter inventory:** `agents.json` contains a dated snapshot of supported agent IDs documented by Vercel's Skills CLI. It includes targets such as Claude Code, Codex, Qwen Code, Gemini CLI, OpenCode, Cursor, Windsurf, Cline, Roo, Kilo, GitHub Copilot, Goose, Warp, Zed and many more.
- **Selective install:** install the same canonical local skill collection to all detected/supported agents or select exact agent IDs.
- **Claude Desktop exports:** create one ZIP per skill for manual upload through Claude's Skills UI.
- **Evidence-labelled integrations:** Codex, Qwen and Junie can use the shared `.agents/skills` convention; Kiro supports local/GitHub import; Claude has an account directory; Cursor and VS Code use their own local/marketplace workflows. OpenAI APIs can mount reviewed skills in sandbox capability directories. ChatGPT Skills UI upload is workspace/plan-gated and not a universal local-folder sync. See `AI_AGENT_INTEGRATION_MATRIX.md`.
- **Separate ecosystem catalogs:** MCP servers, plugins, extensions, connectors, Kiro Powers and workflow nodes are categorized separately; they are not mislabeled as portable skills.
- **App check:** detect common CLI executables and known Windows app/config paths. Detection is a heuristic presence check, not a full version/health test.
- **Quarantine-first registry snapshots:** skills.sh file snapshots are downloaded to `incoming/skills-sh`; they are never automatically promoted or executed. MCP Registry sync downloads metadata only.
- **Offline dashboard:** rebuild `dashboard.html` to search the ecosystem, sources, marketplaces and integration matrix without a hosted service.
- **Existing features retained:** Git sync, `SKILL.md` validation, de-duplication, provenance, local catalog, feedback ranking, scheduled discovery, static review scan and opt-in self-update.

## v4.1.4 publisher hotfix

This release fixes two Windows PowerShell 5.1 publishing issues. First, successful Python unittest progress written to stderr is no longer mistaken for a failed test run. Second, first-time Git setup now checks the configured remotes before querying `origin`, then adds the target remote when it is missing. The Git output helper also safely handles expected native-command stderr while preserving the script error preference. If v4.1.3 already initialized `.git` but stopped before adding `origin`, either extract v4.1.4 into a fresh folder or run `git remote add origin https://github.com/ujjawalkaushik1110/skillhub.git` in the existing SkillsHub directory before rerunning the publisher. Do not force-push.

## Publish this project to GitHub

See [GITHUB_PUBLISHING.md](GITHUB_PUBLISHING.md) for the complete publishing and recovery guide. This release includes **`PUBLISH_TO_GITHUB.bat`** for publishing the project to [ujjawalkaushik1110/skillhub](https://github.com/ujjawalkaushik1110/skillhub). Double-click it from the extracted SkillsHub folder. It checks Git, GitHub CLI and Python 3.10+ (including the actual interpreter selected by the Python launcher); installs Git/GitHub CLI through Windows Package Manager only after asking; signs in through the browser; validates Python sources, JSON catalogs and unit tests; checks common credential patterns; configures the Git remote; updates the GitHub repository description, homepage and topics; then commits and pushes the project and verifies that the remote branch points to the same commit as the local checkout.

The publisher does **not** force-push or delete remote history. If the remote already has an initial README or other files, it attempts a non-destructive merge and stops if it cannot resolve conflicts safely. It excludes downloaded Git working trees, imported skill folders, local feedback, registry snapshots, logs, exports, generated integrations, backups and credential files by default. This protects third-party licenses and local/private material; curate any content you want to publish deliberately.

**Authentication:** the publisher uses GitHub CLI's browser login and credential setup. It never asks you to paste a token into the batch file or save a token in the repository. Your GitHub account must have write access to the target repository; repository metadata changes require the appropriate repository permissions. See [GitHub CLI authentication](https://docs.github.com/en/github-cli/github-cli/authenticating-with-github-cli) and [Git Credential Manager](https://docs.github.com/en/get-started/git-basics/caching-your-github-credentials-in-git?platform=windows).

If a prerequisite is missing, the script offers to install Git or GitHub CLI with `winget`. If installation is unavailable, install them manually and rerun the batch file. The full log is saved to `logs/github-publish.log`.

## Setup on Windows

1. Extract the ZIP to a permanent folder, for example `C:\\AI\\SkillsHub`.
2. Install [Git](https://git-scm.com/), [Python 3.10+](https://www.python.org/downloads/) and [Node.js LTS](https://nodejs.org/) (npm/npx comes with Node.js).
3. Double-click `START_HERE.bat`.
4. Choose **1 — Broad discover + download/update** for the normal scan. Option **6** is the larger exhaustive scan and can consume significantly more bandwidth, storage and API quota.
5. Review the source and skill files, then choose **3 — selected agent install** or run the installation command below.

For first use, a sensible selection is Claude Code, Codex, Qwen Code, Gemini CLI, OpenCode, Cursor, Windsurf, Cline, Roo Code, Kilo Code, GitHub Copilot, Goose and Zed. You do not need to install every listed agent application.

## Commands

Run from the extracted `SkillsHub` folder in PowerShell:

```powershell
# Broad discovery and download/update from skills.sh, curated GitHub indexes, GitHub and GitLab metadata search
py -3 .\\scripts\\skillshub.py auto --discover --pages 10 --github-pages 1 --gitlab-pages 1 --max-repos 200 --max-total-sources 500 --audit-after

# Larger discovery (can consume significant bandwidth/disk and hit GitHub API limits)
py -3 .\\scripts\\skillshub.py auto --discover --exhaustive

# List all AI apps/agents/runtimes in the bundled inventory
py -3 .\\scripts\\skillshub.py apps

# Show apps detected on this Windows PC
py -3 .\\scripts\\skillshub.py apps --installed-only

# Show supported Vercel Skills CLI agent IDs
py -3 .\\scripts\\skillshub.py agents

# Install skills to a selected group of agent applications
py -3 .\\scripts\\skillshub.py install --agents claude-code,codex,qwen-code,gemini-cli,opencode,cursor,windsurf,cline,roo,kilo,github-copilot,goose,zed

# Install/link all current skills to agents detected/supported by the Vercel Skills CLI
py -3 .\\scripts\\skillshub.py install

# Generate direct custom-directory snippets for Qwen Code and OpenCode
py -3 .\\scripts\\skillshub.py generate-configs

# Export one ZIP per skill for manual Claude Desktop import
py -3 .\\scripts\\skillshub.py export-claude

# Browse skills sources and separate MCP/plugin/extension directories
py -3 .\\scripts\\skillshub.py catalogs

# List, audit, recommend, give feedback, schedule, or add a source
py -3 .\\scripts\\skillshub.py list
py -3 .\\scripts\\skillshub.py audit
py -3 .\\scripts\\skillshub.py recommend "build and test a React dashboard" --limit 10
py -3 .\\scripts\\skillshub.py feedback react-ui 5 --note "Good output"
py -3 .\\scripts\\skillshub.py schedule --interval daily --time 03:00
py -3 .\\scripts\\skillshub.py add-source https://github.com/OWNER/REPO.git
```

## App inventory: what's inside

The `app_catalog.json` inventory is grouped into:

- **Terminal/CLI coding agents:** Claude Code, OpenAI Codex CLI, Qwen Code, Gemini CLI, OpenCode, Mistral Vibe, Kimi Code CLI, Kiro CLI, Goose, Amp, Aider/AiderDesk, OpenHands, OpenClaw, Hermes Agent, Warp, Devin for Terminal, MiniMax Code, iFlow CLI, Crush, Pi, Sarvam Code, Trae, Qoder and Junie.
- **Desktop apps and IDE integrations:** Claude Desktop, ChatGPT Desktop, Codex desktop/IDE, Cursor, Windsurf, Antigravity, VS Code + GitHub Copilot, Cline, Roo Code, Kilo Code, Continue, Zed, Kiro IDE, Replit Agent, Factory Droid, Augment, Tabnine, Zencoder, IBM Bob and more.
- **Local model runtimes:** Ollama, LM Studio, llama.cpp, vLLM, Docker Model Runner, Jan, Open WebUI, AnythingLLM and GPT4All.
- **AI workflow builders:** n8n, Dify, Flowise, Langflow and ComfyUI.

The list is an inventory with official download/documentation links, not a claim that each application can read Agent Skills. `integration` tells you whether it uses the Skills CLI adapter, a native configurable directory, manual ZIP import, rules/context, a provider backend, or workflow connectors.

## One collection, different adapters

The canonical collection lives in `skills/`. Agent applications discover skills through their own supported paths, so SkillsHub uses the Vercel Skills CLI adapter or documented native directory settings to bridge the collection.

### Supported agent adapters

See `agents.json` for the dated exact IDs. Examples:

```powershell
py -3 .\\scripts\\skillshub.py install --agents claude-code,qwen-code,gemini-cli,opencode,cursor,cline,roo,kilo
```

Unknown target IDs are rejected before installation. The Vercel CLI may add or rename targets; check the latest [supported agents list](https://github.com/vercel-labs/skills/blob/main/docs/agents.md).

### Qwen Code and OpenCode direct path

Run `generate-configs`. It creates:

- `integrations/qwen-settings-snippet.json`
- `integrations/opencode.jsonc-snippet.json`
- `integrations/SHARED_SKILLS_PATH.txt`

Merge the snippets into your existing settings manually after making a backup. SkillsHub does not overwrite application settings. Qwen Code explicitly supports custom `skills.directories`; OpenCode supports additional local skill directories in its config.

### Claude Desktop / Claude App

Run:

```powershell
py -3 .\\scripts\\skillshub.py export-claude
```

It creates `exports/claude-desktop/<skill-name>.zip`. In Claude, go to **Customize > Skills > + > Create skill > Upload a skill**, and select each ZIP. This is an account-level manual upload, not filesystem sync; SkillsHub cannot authenticate or upload on your behalf.

### ChatGPT Desktop / Codex

OpenAI documents a ChatGPT Skills UI with upload, sharing and workspace administration, currently for eligible Business, Enterprise, Healthcare and Edu users (subject to workspace settings). The SkillsHub exporter creates individual ZIPs, but it cannot upload or enable them for you. Codex uses `~/.agents/skills/` globally and `.agents/skills/` per project. The OpenAI Responses API / Agents API can mount reviewed skill directories in sandbox environments. SkillsHub does not sign in to your OpenAI account. For local coding agent integrations, use the Codex adapter where supported.

## Where to get more skills and AI extensions

The core skill sources are in `sources.json` and the catalog indexes below:

- [skills.sh](https://skills.sh/) — searchable community registry.
- [Agent Skills specification](https://agentskills.io/) — standard and format reference.
- [Anthropic Skills](https://github.com/anthropics/skills) — examples and skill bundles.
- [Vercel Agent Skills](https://github.com/vercel-labs/agent-skills) — Vercel skill collection.
- [VoltAgent Awesome Agent Skills](https://github.com/VoltAgent/awesome-agent-skills) — curated catalog of official/community skills.
- [Composio Awesome Claude Skills](https://github.com/ComposioHQ/awesome-claude-skills) — Claude skill index.
- [Composio Awesome Codex Skills](https://github.com/composio-community/awesome-codex-skills) — Codex skill index.
- [sickn33 Agentic Awesome Skills](https://github.com/sickn33/agentic-awesome-skills) — broad community collection.
- [Awesome Claude Code](https://github.com/hesreallyhim/awesome-claude-code) — Claude Code plugins, commands, hooks and skill references.
- [wshobson/agents](https://github.com/wshobson/agents) — reusable agents, commands and workflows.
- [Microsoft Skills](https://github.com/microsoft/skills) — Microsoft skill repository.
- [Google Agent Skills](https://github.com/google/skills) — first-party Google product and Cloud skills.
- [Hugging Face Skills](https://github.com/huggingface/skills) — Hub, dataset, model training and evaluation skills; also offers `hf skills add`.
- [Skill Me](https://skillme.dev/) and [GitHub collection](https://github.com/SkillMedev/skills) — third-party catalog; review provenance and license.
- [Emmraan Agent Skills](https://github.com/Emmraan/agent-skills) — community bundle; inspect nested licenses.
- [Junminhong Awesome Agent Skills](https://github.com/junminhong/awesome-agent-skills) — links-only skills and tooling directory.
- [Janpopovic Awesome Agent Skills](https://github.com/janpopovic/awesome-agent-skills-1) — curated collection with source/license notes.
- [Sandy4321 Awesome Agent Skills](https://github.com/Sandy4321/awesome-agent-skills-july2026) — large curated directory; check each upstream.
- [GitHub Awesome Copilot](https://github.com/github/awesome-copilot) — Copilot prompts, instructions and agent resources.
- [Awesome OpenClaw Skills](https://github.com/VoltAgent/awesome-openclaw-skills) — OpenClaw ecosystem index; not all entries are standard `SKILL.md` folders.

The discovery system uses `skills.sh` API pages, README links in configured curated GitHub indexes, and GitHub repository metadata search. Marketplace and non-GitHub directories are cataloged separately because many do not expose public bulk-download APIs. GitHub repository search is not full source-code search and has API rate limits. Add private, self-hosted or non-GitHub sources manually where you have access.

## MCP, plugins, extensions and automation tools

These are powerful but **not the same as Agent Skills**. Browse `mcp_catalogs.json`, `SKILL_SOURCES_CATALOG.md` or run `catalogs` for:

- Official [Model Context Protocol Registry](https://registry.modelcontextprotocol.io/)
- [Model Context Protocol servers](https://github.com/modelcontextprotocol/servers)
- [Smithery](https://smithery.ai/), [Glama MCP](https://glama.ai/mcp/servers), [mcp.so](https://mcp.so/)
- [Awesome MCP Servers](https://github.com/punkpeye/awesome-mcp-servers)
- [Claude Code official plugins](https://github.com/anthropics/claude-plugins-official)
- Qwen Code Extensions, Gemini CLI Extensions and [n8n integrations](https://n8n.io/integrations/)

MCP servers can execute programs, access APIs, read files or send data. Review source code, scopes, secrets, network permissions and publisher before enabling any server.

## Important distinctions and safety

- **Ollama/LM Studio/vLLM are model servers, not coding agents.** Connect a runtime to an agent that can load skills.
- **Agent Skills, `AGENTS.md`/`CLAUDE.md`/`GEMINI.md`, commands, subagents, plugins and MCP servers are different formats.** See `RULES_AND_EXTENSIONS_GUIDE.md`.
- **SkillsHub does not download or install every app listed.** It provides official links and skill integration methods; you choose which apps to install and sign into.
- **The Claude Desktop export is a ZIP generator only.** It does not upload skills to Claude.
- **Public does not mean safe or open source.** Review each skill's scripts, source history, license and attribution before installing or using commercially.
- The static scanner is heuristic only; no findings does not prove safety.
- Skill installation is explicit. Scheduled discovery downloads/indexes new skills but does not silently expose them to agents.
- Local 1–5 feedback improves SkillsHub's recommendation ranking only. It does not train or reinforce-learn the underlying AI model.

## License note

The included MIT license applies to the SkillsHub manager code and original documentation. It does not relicense third-party repositories, imported skills, plugins, MCP servers, model weights or app binaries. Check each upstream license before redistribution or commercial use.

## Self-update

This release is configured to check the trusted upstream `ujjawalkaushik1110/skillhub` by default. Publish the project with `PUBLISH_TO_GITHUB.bat` first. Then run `py -3 scripts\skillshub.py self-update --branch main` to check for differences; add `--apply` only after reviewing the staged update list. The update process only copies allowlisted manager, documentation, integration and test files. Local skills, feedback, logs, downloaded sources and `sources.json` are preserved. Use `--repo OWNER/REPOSITORY` only when intentionally switching to another trusted fork.

## Folder layout

```text
SkillsHub/
├── START_HERE.bat
├── PUBLISH_TO_GITHUB.bat       # validate, configure and publish to the project GitHub repo
├── sources.json                 # upstream skill repositories and indexes
├── agents.json                  # Skills CLI adapter ID snapshot
├── app_catalog.json             # desktop, IDE, terminal agent and runtime inventory
├── AI_APPS_CATALOG.md           # human-readable app directory
├── SKILL_SOURCES_CATALOG.md     # skill and MCP/plugin source directory
├── mcp_catalogs.json            # MCP/plugin/extension/workflow directories
├── sources/                     # downloaded Git working trees
├── skills/                      # canonical shared Agent Skills collection
├── exports/claude-desktop/      # generated per-skill ZIP exports
├── integrations/                # generated local path config snippets
├── rules/                       # reserved for agent-specific/project rules
├── logs/                        # discovery, sync and schedule reports
├── backups/                     # opt-in updater backups
└── scripts/                     # downloader, discovery, ecosystem and GitHub publisher helpers
```


## SkillsHub 4.1 additions

This release includes **209 AI ecosystem entries across 20 categories**, **51 configured Git repositories**, **58 discovery/index sources**, **56 registry and marketplace records**, **46 MCP/plugin/workflow directory records**, and **23 agent integration records**. The Skills CLI adapter snapshot lists **79 agent target IDs**. These are catalog counts, not verified counts of unique skills. Some Git repositories are link indexes or platform repositories rather than importable skill packs.

### Expanded 4.1 source network

SkillsHub now catalogs additional cross-agent directories including Agent Plugins Directory, MetaHub, HOL Registry, KitScout, Skills Playground, Harness Hub and Ext Ops Panel. Their public listing counts overlap; directory presence, schema validation, stars or scanner scores are not security guarantees. New Git sources include Trail of Bits curated skills, K-Dense scientific skills, n-skills, official Anthropic knowledge-work plugins, OpenAI Codex plugins and Cursor plugin repositories. Plugin-heavy sources are disabled by default where they may contain hooks or executable code. See [REGISTRY_AND_MARKETPLACE_DIRECTORY.md](REGISTRY_AND_MARKETPLACE_DIRECTORY.md).

The AI app inventory is wider too: it now distinguishes skill-consuming coding agents from model API providers, desktop chat clients, code-review products, automation platforms and skill package managers. This prevents claiming that an app such as Ollama, Msty, CodeRabbit or an API console can directly read the canonical skills folder.

### New registry commands

```powershell
# Save 10 pages from skills.sh (up to 5,000 entries) and 10 cursor pages from the official MCP registry
py -3 .\scripts\skillshub.py registry-sync --skill-pages 10 --mcp-pages 10

# Download the first 100 available full-file snapshots to quarantine
py -3 .\scripts\skillshub.py download-skill-snapshots --limit 100

# Inspect a quarantined folder, then explicitly promote after review
py -3 .\scripts\skillshub.py audit
py -3 .\scripts\skillshub.py promote-incoming OWNER-REPO-SKILL
py -3 .\scripts\skillshub.py promote-incoming OWNER-REPO-SKILL --apply

# Rebuild the offline searchable dashboard
py -3 .\scripts\skillshub.py dashboard

# Create a shared path for agents that officially read ~/.agents/skills
py -3 .\scripts\skillshub.py shared-link
py -3 .\scripts\skillshub.py shared-link --apply
```

The official skills.sh API exposes paginated all-time/trending/hot lists, curated lists, skill file trees and an audit endpoint. Its unfiltered all-time view documents a 100,000-row serving window. This is a registry boundary, not a measure of all skills on the internet. The official MCP Registry API has cursor pagination and latest-version metadata; SkillsHub downloads metadata only. See [DISCOVERY_STRATEGY.md](DISCOVERY_STRATEGY.md), [registry_catalog.json](registry_catalog.json), [SECURITY_MODEL.md](SECURITY_MODEL.md) and [AI_AGENT_INTEGRATION_MATRIX.md](AI_AGENT_INTEGRATION_MATRIX.md).

### Expanded discovery sources

The bundled registry directory now includes additional listings such as Agent Plugins Directory, MetaHub, HOL Registry, KitScout, Skills Playground, Harness Hub and Ext Ops Panel. These are catalogued independently; the current live bulk adapters remain skills.sh and the official MCP Registry. GitLab project search adds public project metadata, not code search. More details and caveats are in [REGISTRY_AND_MARKETPLACE_DIRECTORY.md](REGISTRY_AND_MARKETPLACE_DIRECTORY.md).

### API snapshot quarantine

Some skills.sh records include complete file snapshots. SkillsHub writes these files under `incoming/skills-sh/`. The downloader rejects path traversal and limits individual text files. Snapshot content is not run, installed or made active automatically. A user must inspect the provenance, license and scripts, then explicitly promote a selected snapshot. Not every API record has a downloadable file snapshot.

### One shared folder for compatible agents

Codex documentation describes `~/.agents/skills/` for global skills, and Qwen Code also reads this shared directory. Qwen can additionally use custom paths in `skills.directories`. The `shared-link` command can create a Windows directory junction / POSIX symlink from `~/.agents/skills/` to the SkillsHub canonical `skills/` directory. It is dry-run by default and refuses to replace any existing directory. For other agents, use the adapter or app-specific marketplace documented in [AI_AGENT_INTEGRATION_MATRIX.md](AI_AGENT_INTEGRATION_MATRIX.md).

### Important current-source note

The old `openai/skills` GitHub repository is marked deprecated in its README. Do not treat it as the current official Codex feed; use the current Codex/ChatGPT skills documentation and marketplace guidance instead.


## GitHub publishing and CI

The repository includes a GitHub Actions workflow at `.github/workflows/ci.yml`. It runs the offline test suite and validates root JSON catalogs on pushes and pull requests targeting `main`. Repository description, homepage and topics are recorded in `REPOSITORY_METADATA.json` and are applied by the publishing script.

Local runtime collections are intentionally excluded from public publishing by `.gitignore`. To publish a third-party skill, first review its license, provenance, scripts and secrets, then make a deliberate, documented change to the ignore rules and repository contents.
