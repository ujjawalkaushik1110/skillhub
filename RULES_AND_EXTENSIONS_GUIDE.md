# Rules, prompts, commands, plugins and MCP: keep formats distinct

A central **Agent Skills** folder can be shared across compatible agents, but the following ecosystems are related rather than identical. SkillsHub indexes the public sources and app support; it should not blindly convert or execute them.

| Capability | Common examples | What it does | SkillsHub handling |
|---|---|---|---|
| Agent Skills | `SKILL.md` | On-demand procedural knowledge, templates and scripts | Downloads, validates metadata, indexes and shares |
| Project instructions / rules | `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`, Cursor rules | Persistent project-specific behavior | Keep in `rules/` or project folders; do not mislabel as skills |
| Commands / prompts | Slash commands, prompt templates, command markdown | User-invoked reusable instructions | Index separately; target formats differ |
| Subagents | Agent/persona definitions | Delegate specialized work | Separate `agents/` collection; provider schemas differ |
| Plugins / extensions | Claude Code plugins, Qwen extensions, VS Code extensions | Bundle commands, hooks, tools, MCP servers, skills | Separate catalog; require per-app installation |
| MCP servers | Local processes or remote MCP endpoints | Give an agent tools or data access | Keep endpoint, source, permissions and secrets separate; review before enabling |
| Workflow nodes | n8n nodes, Dify/Flowise/Langflow components | Compose automations and multi-step AI flows | Separate workflow catalog; usually install through each platform |
| Model runtimes | Ollama, LM Studio, vLLM, llama.cpp | Serve models to an agent | Configure as model provider; not a skill host |

## Suggested portable project instruction file

Use an `AGENTS.md` at the root of each code repository for instructions shared by agents that understand it. Keep agent-specific configuration in each tool's supported project folder. Do not copy one tool's frontmatter, hooks or permissions into another format without checking documentation.

## Security boundary

An Agent Skill is not automatically safe because it is text. It can instruct a coding agent to execute bundled scripts, call tools, access credentials, modify source files or contact remote services. MCP servers add an even clearer executable/network trust boundary. Read code, permissions and source history; use least privilege and sandboxing.
