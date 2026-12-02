# Registry and Marketplace Directory

No public index contains every skill, app, plugin or MCP server. This catalog mixes APIs, first-party marketplaces, Git repositories, static indexes and docs; each has different retrieval limits. SkillsHub 4.1 currently records 56 source-directory catalogue entries across its four registry categories, before deduplication across its separate MCP index.

## Skill registries and directories

- **skills.sh API** — Paginated all-time/trending/hot lists, semantic/fuzzy search, official curated list, detail file trees, audit endpoint. [Open](https://skills.sh/docs/api) · Mode: `live-api`
- **SkillCellar** — Aggregated public skill index with curated and GitHub-indexed entries. [Open](https://skillcellar.com/skills) · Mode: `web-directory`
- **Agent Skills standard** — Portable SKILL.md file format and directory structure; not a registry. [Open](https://agentskills.io/specification) · Mode: `specification`
- **GitHub public repository metadata search** — Search repository metadata, README text, names and descriptions. Does not guarantee source-code-wide search for SKILL.md. [Open](https://docs.github.com/en/rest/search/search#search-repositories) · Mode: `live-api-via-discovery-engine`
- **GitHub topics** — Topic based repository discovery; topic membership can be noisy or stale. [Open](https://github.com/topics/agent-skills) · Mode: `dynamic-web-directory`
- **Google Agent Skills** — First-party skills for Google products and cloud/AI workflows. [Open](https://github.com/google/skills) · Mode: `git-repository`
- **Hugging Face Agent Skills** — First-party skills for Hub, datasets, model training, evaluation and Gradio. [Open](https://github.com/huggingface/skills) · Mode: `git-repository-and-hf-cli`
- **Skill Me** — Community hosted catalog; review each skill and license. [Open](https://skillme.dev/) · Mode: `third-party-directory`
- **Emmraan Agent Skills** — Community bundle of SKILL.md files with third-party provenance caveats. [Open](https://github.com/Emmraan/agent-skills) · Mode: `git-repository`
- **Junminhong Awesome Agent Skills** — Links-only catalog, not a package registry. [Open](https://github.com/junminhong/awesome-agent-skills) · Mode: `curated-links-index`
- **Janpopovic Awesome Agent Skills** — Project/license-conscious collection list. [Open](https://github.com/janpopovic/awesome-agent-skills-1) · Mode: `curated-links-index`
- **Sandy4321 Awesome Agent Skills** — Large curated list, verify the upstream source for each item. [Open](https://github.com/Sandy4321/awesome-agent-skills-july2026) · Mode: `curated-links-index`

## MCP registries

- **Official MCP Registry** — Latest-version metadata, search and cursor-based incremental synchronization. [Open](https://registry.modelcontextprotocol.io/) · Mode: `live-api`
- **Glama** — MCP server discovery and metadata. [Open](https://glama.ai/mcp/servers) · Mode: `web-directory`
- **Smithery** — MCP server discovery and hosted deployment. [Open](https://smithery.ai/) · Mode: `web-directory`
- **PulseMCP** — MCP server directory. [Open](https://pulsemcp.com/) · Mode: `web-directory`
- **mcp.so** — Community MCP server index. [Open](https://mcp.so/) · Mode: `web-directory`
- **MCPServers.org** — MCP server catalog and guides. [Open](https://mcpservers.org/) · Mode: `web-directory`

## Plugins, extensions and agent marketplaces

- **Anthropic Claude Code official plugins** —  [Open](https://github.com/anthropics/claude-plugins-official) · Mode: `GitHub marketplace repository`
- **VS Code Agent Customizations** —  [Open](https://code.visualstudio.com/docs/agent-customization/agent-skills) · Mode: `official documentation and marketplace`
- **Qwen Code Extensions** —  [Open](https://qwenlm.github.io/qwen-code-docs/en/users/extension/introduction/) · Mode: `official extension ecosystem`
- **Gemini CLI extensions** —  [Open](https://github.com/topics/gemini-cli-extension) · Mode: `GitHub topic index`
- **Roo Code Marketplace** —  [Open](https://roocodeinc.github.io/Roo-Code/features/marketplace/) · Mode: `official marketplace documentation`
- **Kiro Powers** —  [Open](https://kiro.dev/docs/powers/) · Mode: `official marketplace and package format`
- **Pi extensions** —  [Open](https://docs.pi.dev/latest/extensions) · Mode: `official extension documentation`
- **Claude Unified Directory** — Skills, connectors and plugins directory in Claude. [Open](https://support.claude.com/en/articles/14328846-browse-skills-connectors-and-plugins-in-one-directory) · Mode: `first-party-marketplace`
- **Cursor Marketplace** — Plugins, automations and agent templates. [Open](https://cursor.com/marketplace) · Mode: `first-party-marketplace`
- **GitHub Copilot Plugins** — Install from marketplace, Git or local directory. [Open](https://docs.github.com/en/copilot/how-tos/copilot-in-the-ide/customize-copilot/extend-copilot-with-tools-and-context/using-plugins) · Mode: `first-party-plugin-marketplace`
- **Kiro Powers** — MCP, skills, steering and hooks bundles. [Open](https://kiro.dev/powers/) · Mode: `first-party-power-marketplace`
- **JetBrains Junie Skills** — Skill paths, custom locations and extensions. [Open](https://junie.jetbrains.com/docs/agent-skills.html) · Mode: `first-party-agent-skills`
- **Gemini CLI Agent Skills** — Native on-demand Agent Skills. [Open](https://geminicli.com/docs/cli/using-agent-skills/) · Mode: `first-party-cli-skills`
- **Hugging Face Skills** — Official hf skills install and marketplace guidance. [Open](https://huggingface.co/docs/hub/agents-skills) · Mode: `first-party-agent-skills`

## Automation and integration directories

- **n8n Integrations** —  [Open](https://n8n.io/integrations/) · Mode: `workflow-node directory`
- **Composio** —  [Open](https://composio.dev/) · Mode: `managed app and API integrations`
- **Pipedream** —  [Open](https://pipedream.com/) · Mode: `API integrations and MCP`
- **Zapier MCP** —  [Open](https://zapier.com/mcp) · Mode: `MCP integration gateway`
- **Activepieces** —  [Open](https://www.activepieces.com/) · Mode: `open workflow connector ecosystem`


## Additional cross-agent directories added in SkillsHub 4.1

These are separate discovery/catalogue sources, not all automatic download APIs:

- [Agent Plugins Directory](https://agentpluginsdirectory.com/marketplace) — Agent Plugins manifest ecosystem. Manifest conformance is not a safety guarantee.
- [MetaHub Registry](https://registry.metahub.ai/) — alternative cross-harness skills/plugins/MCP registry. Review its CLI, terms, telemetry and commit-pinning model before using it as an installer.
- [HOL Plugin Registry](https://hol.org/plugins) — cross-agent plugin/MCP directory with scanner signals; a score is not an exploit test or guarantee.
- [KitScout](https://kitscout.dev/) — search index spanning MCP, Claude Code plugins and public GitHub skills; records may be untested.
- [Skills Playground](https://skillsplayground.com/) — searchable skill and MCP directory; verify upstream source links.
- [Harness Hub](https://www.harness-hub.org/skills?type=plugin) — cross-harness skill/plugin catalogue with source and license labels.
- [Ext Ops Panel](https://extops.dev/plugins) — cross-marketplace plugin index; duplicate storefront listings overlap.
- [Vawe directory list](https://github.com/vawe-hq/awesome-agent-skills-directories) and [skill-sets.md directory guide](https://skill-sets.md/articles/find-all-ai-skills-directories/) — find additional registries and marketplaces.

## More Git sources and plugin repositories

New curated/security-focused sources include [Trail of Bits curated skills](https://github.com/trailofbits/skills-curated), [K-Dense scientific skills](https://github.com/K-Dense-AI/claude-scientific-skills), [n-skills](https://github.com/numman-ali/n-skills), plus official/plugin-oriented repositories from [Anthropic](https://github.com/anthropics/knowledge-work-plugins), [OpenAI Codex](https://github.com/openai/plugins) and [Cursor](https://github.com/cursor/plugins). Plugin repositories are disabled by default where they may contain hooks, executables, or non-skill bundles.

