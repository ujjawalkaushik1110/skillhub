# SkillsHub AI ecosystem guide

Checked against public documentation on 2026-12-02. Product names, installation methods and support can change. The machine-readable inventories are `app_catalog.json`, `agents.json` and `mcp_catalogs.json`.

## Main coding agents and apps

### Terminal / CLI agents

- **Claude Code** — terminal coding agent; native skills in `~/.claude/skills/`.
- **OpenAI Codex CLI** — terminal/IDE coding agent; Agent Skills are available in the Codex ecosystem.
- **Qwen Code** — terminal coding agent; supports `~/.qwen/skills`, `~/.agents/skills`, and configurable `skills.directories`.
- **Gemini CLI** — terminal coding agent; supports `~/.gemini/skills` and `~/.agents/skills`.
- **OpenCode** — terminal coding agent; native skill folders and additional configured skill directories.
- **Goose** — open-source desktop/CLI agent with skills and extensions.
- **Mistral Vibe, Kimi Code CLI, Kiro CLI, Amp, Crush, Pi, OpenHands, OpenClaw, Hermes Agent, Warp, Devin for Terminal, MiniMax Code, iFlow CLI** — additional CLI/agent products; check app availability and their own permissions before use.
- **Aider** — terminal pair-programmer with context/rules workflow; not the same integration as an Agent Skills-native app. AiderDesk is listed separately by the Skills CLI.

### Desktop apps and IDE extensions

- **Claude Desktop / Claude App** — use its Customize > Skills interface. SkillsHub creates one ZIP per skill with `export-claude`; account upload is manual.
- **ChatGPT Desktop / Codex** — consult the current Skills UI and Codex docs. SkillsHub does not log in or upload to a cloud account.
- **Cursor, Windsurf, Antigravity, VS Code + Copilot, Cline, Roo Code, Kilo Code, Continue, Zed, Replit Agent, Factory Droid, Augment, Tabnine, Trae, Qoder, Junie** — see `app_catalog.json` for current official pages and integration type.

### Local model runtimes

**Ollama, LM Studio, llama.cpp, vLLM and Docker Model Runner are model runtimes, not coding agents.** They serve models. Connect them to a coding agent (for example, OpenCode, Qwen Code, Continue, Goose or Aider) to give the agent local model access. The agent, not the model server, reads SkillsHub skills.

## Supported agent adapter coverage

`agents.json` is a snapshot of the Vercel Skills CLI's published agent target IDs. The full supported list is broad and includes (among others): AiderDesk, Amp, Antigravity, Claude Code, Cline, Codex, Continue, Cursor, Devin, Droid, Gemini CLI, GitHub Copilot, Goose, Hermes Agent, Kilo, Kiro CLI, Kimi Code CLI, Mistral Vibe, OpenClaw, OpenCode, OpenHands, Qoder, Qwen Code, Roo Code, Trae, Windsurf and Zed.

Install a selected set using exact IDs:

```powershell
py -3 .\scripts\skillshub.py install --agents claude-code,codex,qwen-code,gemini-cli,opencode,cursor,windsurf,cline,roo,kilo,github-copilot,goose,zed
```

Install all skills into all agents detected/supported by the current Skills CLI:

```powershell
py -3 .\scripts\skillshub.py install
```

The installer may create copies or links according to the Skills CLI and target app. Keep the canonical SkillsHub folder in a permanent location.

## One central folder: the important distinction

SkillsHub stores the canonical collection in `skills/`. Supported agents often need their own discovery path. The Skills CLI installs/links skills to those paths, so all agents can use the same source collection without requiring every application to support a single custom-folder setting.

Some agents can read the shared source folder directly:

- **Qwen Code:** run `generate-configs`, then merge `integrations/qwen-settings-snippet.json` into your Qwen `settings.json` `skills.directories` setting. This is a user action; existing settings are not overwritten.
- **OpenCode:** merge the `skills` array from `integrations/opencode.jsonc-snippet.json` into your OpenCode config.
- **Gemini CLI:** use the shared `.agents/skills` location or its `/skills link <path>` command where supported by your CLI version.
- **Most other supported agents:** use the Skills CLI adapter, not a guessed config file.

## Claude Desktop import

Run:

```powershell
py -3 .\scripts\skillshub.py export-claude
```

This writes `exports/claude-desktop/<skill-name>.zip`. In Claude Desktop/Claude App, open **Customize > Skills > + > Create skill > Upload a skill** and choose each ZIP. This is manual and requires the corresponding account feature. It is not a background sync API.

## Where to get skills and other capabilities

### Agent Skills / SKILL.md sources

- `https://skills.sh/` — skill directory and search.
- `https://agentskills.io/` — open Agent Skills format and specification.
- `https://github.com/anthropics/skills` — Anthropic skill examples and bundles.
- `https://github.com/vercel-labs/agent-skills` — Vercel skill collection.
- `https://github.com/VoltAgent/awesome-agent-skills` — curated skill index.
- `https://github.com/ComposioHQ/awesome-claude-skills` — Claude skills index.
- `https://github.com/composio-community/awesome-codex-skills` — Codex skills index.
- `https://github.com/sickn33/agentic-awesome-skills` — large community collection.
- `https://github.com/hesreallyhim/awesome-claude-code` — Claude Code plugins, commands, hooks and skill references.
- `https://github.com/wshobson/agents` — agents, commands and reusable workflows.
- `https://github.com/microsoft/skills` — Microsoft skill repository.
- `https://github.com/github/awesome-copilot` — Copilot instructions, prompts, agents and skill-related resources.
- `https://github.com/VoltAgent/awesome-openclaw-skills` — OpenClaw skills index; not every entry uses the same standard.

The collectors only import folders with valid `SKILL.md` frontmatter. Other material (rules, prompts, agents, commands, plugins and MCP servers) is cataloged separately; it is not rewritten into a skill automatically.

### MCP servers, plugins, extensions and connectors (separate ecosystem)

See `mcp_catalogs.json` or run `py -3 scripts/skillshub.py catalogs`. The index includes the official MCP Registry, the MCP servers GitHub project, Smithery, Glama, mcp.so, Claude Code plugins, Qwen extensions and n8n integrations.

An MCP server is an executable or remote tool endpoint, not a skill. Treat its permissions, credential scopes, network access and command execution separately from reading a SKILL.md file.

## What SkillsHub does not do

- It cannot enumerate the whole internet or private repositories. It discovers across selected public registries, curated lists and GitHub repository search.
- It cannot install every app, activate subscriptions, bypass logins, or upload into Claude/ChatGPT cloud accounts.
- It does not merge incompatible agent systems (MCP servers, hooks, rules, custom modes, slash commands, plugins) into one universal format.
- It does not train Claude, Qwen, Codex or any other underlying model. Local feedback affects SkillsHub's own recommendation ranking only.
- A successful static audit does not mean a skill is safe. Read its instructions and scripts before allowing an agent to use it.
