# AI Agent Integration Matrix

Checked: **2026-12-02**. Integration records: **23**.

Use native common directories only where official documentation supports them. Otherwise use the Skills CLI adapter, agent marketplace, repository plugin, or manual export. Do not assume every desktop application reads a filesystem folder. Every integration mode is evidence-labelled; availability and locations can change with product versions. Never infer that a desktop app supports a global symlink merely because its CLI counterpart does.

## Per-agent integration methods

### OpenAI Codex CLI / Codex IDE
- **Mode:** `native-shared-location`
- **Global/user location:** `~/.agents/skills/`
- **Project location:** `.agents/skills/`
- **Evidence:** Official Codex documentation specifies ~/.agents/skills globally and .agents/skills per repository.
- **Setup:** Can point the canonical folder to this location by junction/symlink or supported installer.
- **Documentation:** https://developers.openai.com/codex/skills/

### Qwen Code
- **Mode:** `native-shared-location-and-configurable-directory`
- **Global/user location:** `~/.agents/skills/ and ~/.qwen/skills/`
- **Project location:** `.agents/skills/ and .qwen/skills/`
- **Evidence:** Qwen docs state it reads ~/.agents/skills and supports skills.directories custom folders.
- **Setup:** Use ~/.agents/skills where suitable or merge integrations/qwen-settings-snippet.json.
- **Documentation:** https://qwenlm.github.io/qwen-code-docs/en/users/features/skills/

### Claude Code
- **Mode:** `skills-cli-or-native-agent-directory`
- **Global/user location:** `~/.claude/skills/`
- **Project location:** `.claude/skills/`
- **Evidence:** Claude Code provides its own skill locations and plugin system; use current CLI docs for version-specific behavior.
- **Setup:** Preferred adapter: npx skills add ... -a claude-code.
- **Documentation:** https://code.claude.com/docs/en/skills

### OpenCode
- **Mode:** `skills-cli-or-native-config`
- **Global/user location:** `~/.config/opencode/skills/`
- **Project location:** `.opencode/skills/`
- **Evidence:** OpenCode documents skill folders and configurable paths; confirm current config schema.
- **Setup:** Use Skills CLI adapter or merge OpenCode directory configuration.
- **Documentation:** https://opencode.ai/docs/skills/

### Cursor
- **Mode:** `skills-cli-or-marketplace`
- **Global/user location:** `~/.cursor/skills/ and ~/.agents/skills/`
- **Project location:** `.cursor/skills/ and .agents/skills/`
- **Evidence:** Cursor docs describe local skill directories, team marketplace and GitHub plugin packaging.
- **Setup:** Use Skills CLI adapter or install through Cursor customization marketplace/plugin.
- **Documentation:** https://cursor.com/docs/skills

### VS Code + GitHub Copilot
- **Mode:** `marketplace-or-harness-supported-folder`
- **Global/user location:** `See current selected harness skill locations`
- **Project location:** `See current selected harness skill locations`
- **Evidence:** VS Code documents skills, customization marketplace, extensions and MCP-provided experimental skills; exact paths vary by harness.
- **Setup:** Use Agent Customizations > Browse or a Skills CLI adapter where supported; verify in a fresh session.
- **Documentation:** https://code.visualstudio.com/docs/agent-customization/agent-skills

### GitHub Copilot CLI
- **Mode:** `agent-skill-support-and-customization`
- **Global/user location:** `See current Copilot CLI skill locations`
- **Project location:** `See current Copilot CLI skill locations`
- **Evidence:** GitHub docs list Agent Skills and other customization surfaces; check latest locations.
- **Setup:** Install via adapter if current Skills CLI target supports it; validate by asking agent to list skills.
- **Documentation:** https://docs.github.com/en/copilot/concepts/agents/about-agent-skills

### Gemini CLI
- **Mode:** `skills-cli-or-extension`
- **Global/user location:** `~/.agents/skills/ (check version docs)`
- **Project location:** `.agents/skills/ (check version docs)`
- **Evidence:** Gemini CLI provides extensions/context customization; exact direct skills path is version-dependent.
- **Setup:** Use Skills CLI target or Gemini extension; verify in a new session.
- **Documentation:** https://github.com/google-gemini/gemini-cli

### Cline
- **Mode:** `skills-cli-or-native-skills`
- **Global/user location:** `~/.cline/skills/`
- **Project location:** `.cline/skills/`
- **Evidence:** Cline skills repository documents Agent Skills compatibility and per-agent directories.
- **Setup:** Use Skills CLI or Cline Marketplace; manually inspect remote skills before install.
- **Documentation:** https://github.com/cline/skills

### Roo Code
- **Mode:** `marketplace-modes-and-mcp`
- **Global/user location:** `Roo-specific configuration`
- **Project location:** `Project/global modes and MCP configuration`
- **Evidence:** Roo Marketplace exposes MCPs and Modes; do not equate Modes with portable Agent Skills.
- **Setup:** Use marketplace for Roo-native modes/MCP; use adapter only for supported skill folders.
- **Documentation:** https://roocodeinc.github.io/Roo-Code/features/marketplace/

### Kiro
- **Mode:** `skills-powers-and-steering`
- **Global/user location:** `Kiro user skill/Powers settings`
- **Project location:** `.kiro/skills/`
- **Evidence:** Kiro supports portable Skills, Kiro-specific Steering and Powers bundles.
- **Setup:** Use Kiro docs/marketplace for Powers; store project skills at .kiro/skills/.
- **Documentation:** https://kiro.dev/docs/skills/

### Pi
- **Mode:** `skills-and-extensions`
- **Global/user location:** `~/.pi/agent/skills/ and ~/.pi/agent/extensions/`
- **Project location:** `.pi/skills/ and .pi/extensions/`
- **Evidence:** Pi documents its own extension locations; skill support path should be checked against current skill docs.
- **Setup:** Use Skills CLI target when supported; treat extensions as executable code.
- **Documentation:** https://docs.pi.dev/latest/extensions

### Goose
- **Mode:** `skills-extension`
- **Global/user location:** `Goose configured skill locations`
- **Project location:** `Project recipes/skills according to current docs`
- **Evidence:** Goose has filesystem and built-in skill/extension support; paths are version- and config-dependent.
- **Setup:** Use Goose extension system and verify its skill discovery.
- **Documentation:** https://block.github.io/goose/docs/

### Claude Desktop / Claude App
- **Mode:** `manual-skill-zip-upload`
- **Global/user location:** `Account-level Skills interface`
- **Project location:** `Not filesystem-synced`
- **Evidence:** Desktop app uses UI-based import/management; it is not automatically synced by a local symlink.
- **Setup:** Generate one ZIP per skill and upload using the app Skills UI.
- **Documentation:** https://support.anthropic.com/

### ChatGPT Desktop / ChatGPT Work
- **Mode:** `workspace-eligible-skills-ui`
- **Global/user location:** `ChatGPT sidebar > Plugins > Plugin Directory > Skills; upload via Add > Upload from your computer`
- **Project location:** `Codex local repo skills are separate`
- **Evidence:** OpenAI Help Center describes skills upload/create/share; current availability is for eligible Business, Enterprise, Healthcare and Edu users subject to workspace settings. Uploaded skills are scanned and may be marked Needs Review or Blocked.
- **Setup:** For eligible accounts, upload reviewed skill ZIPs through the Skills UI. SkillsHub can export one ZIP per skill; it cannot activate skills or bypass workspace eligibility.
- **Documentation:** https://help.openai.com/en/articles/20001066-skills-in-chatgpt

### Ollama / LM Studio / vLLM / llama.cpp
- **Mode:** `model-provider-not-skill-host`
- **Global/user location:** `N/A`
- **Project location:** `N/A`
- **Evidence:** These runtimes serve models; a separate agent application must load the SkillsHub files.
- **Setup:** Connect runtime to a compatible agent (e.g. OpenCode, Qwen Code, Continue or Aider).
- **Documentation:** https://ollama.com/

### JetBrains Junie / Junie CLI
- **Mode:** `native-shared-and-custom-locations`
- **Global/user location:** `~/.agents/skills/ and ~/.junie/skills/ (Windows: %USERPROFILE%\.junie\skills\)`
- **Project location:** `.agents/skills/ and .junie/skills/`
- **Evidence:** Current Junie docs explicitly list user scope, .agents/skills locations and custom skill locations.
- **Setup:** Preferred shared path is ~/.agents/skills; alternatively configure skill-locations or use a supported import.
- **Documentation:** https://junie.jetbrains.com/docs/agent-skills.html

### Kiro IDE / Kiro CLI / Kiro Web
- **Mode:** `native-import-and-global-project-locations`
- **Global/user location:** `~/.kiro/skills/`
- **Project location:** `.kiro/skills/`
- **Evidence:** Kiro documents workspace/global scope and importing from GitHub repository skill folders or local folders; Powers are a separate bundle format.
- **Setup:** Use local/global import or configure skill:// resources; install Kiro Powers from the marketplace when MCP/tool bundles are needed.
- **Documentation:** https://kiro.dev/docs/skills/

### Hugging Face Skills / hf CLI
- **Mode:** `hf-cli-skill-manager-and-agent-install`
- **Global/user location:** `HF CLI manages global skills; also ~/.agents/skills/ for Codex shared use`
- **Project location:** `Repository/global locations per target agent`
- **Evidence:** Official Hugging Face docs list hf skills add and client install paths for Claude Code, Codex, Gemini CLI and Cursor.
- **Setup:** Use hf skills add <skill-name> --global for HF-managed skills or harvest from the official huggingface/skills repo into SkillsHub.
- **Documentation:** https://huggingface.co/docs/hub/agents-skills

### VS Code + GitHub Copilot Agent Customizations
- **Mode:** `marketplace-github-feed-and-agent-skill-paths`
- **Global/user location:** `Personal agent customization paths depend on selected harness`
- **Project location:** `.github/skills/ and agent-specific project paths where supported`
- **Evidence:** VS Code documentation describes marketplace sources, GitHub Feed and skill folders; paths depend on harness; experimental feed requires a compatible harness.
- **Setup:** Use Agent Customizations > Browse or install plugin from a Git/local source; verify the skill appears in selected agent harness.
- **Documentation:** https://code.visualstudio.com/docs/agent-customization/agent-skills

### GitHub Copilot CLI Plugins
- **Mode:** `cli-plugin-marketplace-and-local-git`
- **Global/user location:** `~/.copilot/installed-plugins/`
- **Project location:** `Plugin/skill folders according to plugin manifest`
- **Evidence:** VS Code docs report plugins installed by Copilot CLI are discovered from ~/.copilot/installed-plugins/.
- **Setup:** Install trusted plugins from a marketplace or Git source through Copilot CLI; VS Code can discover supported installed plugins.
- **Documentation:** https://code.visualstudio.com/docs/agent-customization/agent-plugins

### Claude Desktop / Claude App / Cowork
- **Mode:** `account-directory-skill-plugin-connector-ui`
- **Global/user location:** `Claude account-level Customize > Skills / Connectors / Plugins`
- **Project location:** `Not a local filesystem-linked skill location`
- **Evidence:** Claude help documentation updated 2026-09-25 describes a unified directory; skills can be browsed/added in-app and plugins can surface skills across Claude products.
- **Setup:** Use SkillsHub export-claude for individual ZIPs or install account directory entries manually; no unattended account upload.
- **Documentation:** https://support.claude.com/en/articles/14328846-browse-skills-connectors-and-plugins-in-one-directory

### OpenAI Responses API / Agents API
- **Mode:** `sandbox-capability-directories`
- **Global/user location:** `Mount local skill folders into the sandbox and register absolute parent paths in environment.capability_directories`
- **Project location:** `Sandbox/workspace path such as /workspace/capabilities/engineering/`
- **Evidence:** Official OpenAI API documentation describes local/hosted skill bundles for Responses API shell tools and capability directories for Agents API sessions.
- **Setup:** Prepare and review the skill directory, make it available inside the sandbox, then register its unique absolute parent directory in capability_directories. Do not expose arbitrary unreviewed public skills to end users.
- **Documentation:** https://developers.openai.com/api/docs/guides/tools-skills

## Important OpenAI integration distinctions

- **ChatGPT Skills UI:** OpenAI documents upload/create/share controls in the Plugin Directory > Skills tab. Current availability is for eligible Business, Enterprise, Healthcare and Edu users, subject to workspace settings. Uploaded skills are scanned and may be marked Needs Review or Blocked. SkillsHub can export one ZIP per skill but cannot upload or enable it for you. [Official Help Center](https://help.openai.com/en/articles/20001066-skills-in-chatgpt).
- **Responses API / Agents API:** reviewed skill folders can be mounted into the sandbox. Agents API sessions register absolute, unique parent directories that already exist inside the sandbox through `environment.capability_directories`. [Official API documentation](https://developers.openai.com/api/docs/guides/tools-skills).
- **Codex local skills:** global `~/.agents/skills/`; project `.agents/skills/`. [Official Codex skills docs](https://developers.openai.com/codex/skills/).

These are three distinct integration surfaces. An API sandbox mount is not the same as ChatGPT account upload, and neither is the same as a local Codex folder.
