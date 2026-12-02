# AI Apps and Agent Ecosystem Catalog

Inventory generated for SkillsHub 4.1.4. There are 209 entries across 20 categories.

**Important:** entries are not all skill hosts. Check each app’s `integration` field, `status` and notes. Local model runtimes and API providers supply models; hosted creative apps and code-review products do not automatically load Agent Skills.

## Terminal / CLI coding agents

- **Claude Code** — `skills-cli` · Skills CLI target: `claude-code`. [Website](https://www.anthropic.com/claude-code) · [Docs](https://code.claude.com/docs/en/skills)
  - Native filesystem skills; global ~/.claude/skills and project .claude/skills.
- **OpenAI Codex CLI** — `skills-cli` · Skills CLI target: `codex`. [Website](https://openai.com/codex/) · [Docs](https://developers.openai.com/codex/skills/)
  - Agent Skills support; Vercel installer uses the shared .agents/skills convention.
- **Qwen Code** — `native-custom-directory` · Skills CLI target: `qwen-code`. [Website](https://qwenlm.github.io/qwen-code-docs/) · [Docs](https://qwenlm.github.io/qwen-code-docs/en/users/features/skills/)
  - Native skills; ~/.qwen/skills, ~/.agents/skills, and configurable skills.directories.
- **Gemini CLI** — `skills-cli` · Skills CLI target: `gemini-cli`. [Website](https://github.com/google-gemini/gemini-cli) · [Docs](https://geminicli.com/docs/cli/using-agent-skills/)
  - Native skills; ~/.gemini/skills and ~/.agents/skills.
- **OpenCode** — `native-configurable-directory` · Skills CLI target: `opencode`. [Website](https://opencode.ai/) · [Docs](https://opencode.ai/docs/skills/)
  - Native skills; ~/.config/opencode/skills, ~/.agents/skills, and configurable skills paths.
- **Mistral Vibe** — `skills-cli` · Skills CLI target: `mistral-vibe`. [Website](https://mistral.ai/) · [Docs](https://docs.mistral.ai/)
  - Supported by the Vercel Skills CLI; verify features in the current version.
- **Kimi Code CLI** — `skills-cli` · Skills CLI target: `kimi-code-cli`. [Website](https://www.kimi.com/) · [Docs](https://moonshotai.github.io/kimi-cli/)
  - Supported by the Vercel Skills CLI; confirm the active CLI and model access separately.
- **Kiro CLI** — `skills-cli` · Skills CLI target: `kiro-cli`. [Website](https://kiro.dev/) · [Docs](https://kiro.dev/docs/cli/)
  - Native skill resources; custom agents can declare skill:// resources.
- **Goose CLI** — `skills-cli` · Skills CLI target: `goose`. [Website](https://block.github.io/goose/) · [Docs](https://block.github.io/goose/docs/)
  - Open-source agent with filesystem skills and extension ecosystem.
- **Amp CLI** — `skills-cli` · Skills CLI target: `amp`. [Website](https://ampcode.com/) · [Docs](https://ampcode.com/manual#skills)
  - Skills CLI supports Amp; uses the shared .agents/skills convention.
- **Aider** — `rules-or-context`. [Website](https://aider.chat/) · [Docs](https://aider.chat/docs/)
  - Aider uses repo maps, conventions and read-only/context files; not a direct Agent Skills target in the current Vercel installer table. AiderDesk is supported separately.
- **AiderDesk** — `skills-cli` · Skills CLI target: `aider-desk`. [Website](https://aiderdesk.com/) · [Docs](https://aiderdesk.com/)
  - Listed as a supported target by the Vercel Skills CLI.
- **OpenHands CLI / SDK** — `skills-cli` · Skills CLI target: `openhands`. [Website](https://openhands.dev/) · [Docs](https://docs.openhands.dev/)
  - Agent Skills supported; tool/runtime configuration remains separate.
- **OpenClaw** — `skills-cli` · Skills CLI target: `openclaw`. [Website](https://openclaw.ai/) · [Docs](https://docs.openclaw.ai/)
  - Agent skills plus plugins/channels; review third-party skills carefully.
- **Hermes Agent** — `skills-cli` · Skills CLI target: `hermes-agent`. [Website](https://github.com/NousResearch/hermes-agent) · [Docs](https://github.com/NousResearch/hermes-agent)
  - Listed as a supported Skills CLI target. Check its own skill/tool permission model.
- **Warp Agent** — `skills-cli` · Skills CLI target: `warp`. [Website](https://www.warp.dev/) · [Docs](https://docs.warp.dev/)
  - Warp terminal and agent workflows; Vercel Skills CLI lists Warp.
- **Devin for Terminal** — `skills-cli` · Skills CLI target: `devin`. [Website](https://devin.ai/) · [Docs](https://docs.devin.ai/)
  - Skills CLI target; account/product availability may vary.
- **MiniMax Code** — `skills-cli` · Skills CLI target: `minimax-code`. [Website](https://www.minimax.io/) · [Docs](https://platform.minimax.io/document/)
  - Skills CLI target; confirm current CLI distribution and compatibility.
- **iFlow CLI** — `skills-cli` · Skills CLI target: `iflow-cli`. [Website](https://platform.iflow.cn/) · [Docs](https://platform.iflow.cn/)
  - Listed by the Vercel Skills CLI as a target.
- **Crush** — `skills-cli` · Skills CLI target: `crush`. [Website](https://github.com/charmbracelet/crush) · [Docs](https://github.com/charmbracelet/crush)
  - Terminal AI coding agent; Skills CLI target.
- **Pi** — `skills-cli` · Skills CLI target: `pi`. [Website](https://github.com/badlogic/pi-mono) · [Docs](https://github.com/badlogic/pi-mono)
  - Extensible terminal coding agent; Skills CLI target.
- **Sarvam Code** — `skills-cli` · Skills CLI target: `sarvam-code`. [Website](https://www.sarvam.ai/) · [Docs](https://www.sarvam.ai/)
  - Listed by the Vercel Skills CLI as a target.
- **Trae** — `skills-cli` · Skills CLI target: `trae`. [Website](https://www.trae.ai/) · [Docs](https://docs.trae.ai/)
  - AI IDE; Skills CLI target. Check feature availability in your region/build.
- **Qoder** — `skills-cli` · Skills CLI target: `qoder`. [Website](https://qoder.com/) · [Docs](https://docs.qoder.com/)
  - AI coding IDE; Skills CLI target.
- **Junie** — `skills-cli` · Skills CLI target: `junie`. [Website](https://www.jetbrains.com/junie/) · [Docs](https://www.jetbrains.com/junie/)
  - JetBrains coding agent; Skills CLI target.

## Desktop AI apps and IDE integrations

- **Claude Desktop / Claude App** — `manual-skill-zip`. [Website](https://claude.ai/download) · [Docs](https://support.claude.com/en/articles/12512180-use-skills-in-claude)
  - Skills are added from Customize > Skills. SkillsHub can export one ZIP per skill; cloud upload is a manual/account action. Claude Code is a separate filesystem-based integration.
- **ChatGPT Desktop** — `skill-ui-or-plugin`. [Website](https://chatgpt.com/download/) · [Docs](https://learn.chatgpt.com/docs/build-skills)
  - ChatGPT desktop app combines Chat, Work and Codex; ChatGPT Skills UI is currently documented for eligible Business, Enterprise, Healthcare and Edu users subject to workspace settings. No universal filesystem folder sync.
- **Codex Desktop / IDE extension** — `skills-cli` · Skills CLI target: `codex`. [Website](https://openai.com/codex/) · [Docs](https://developers.openai.com/codex/skills/)
  - Codex shares the Agent Skills ecosystem; CLI/IDE use local filesystem skill folders.
- **Cursor** — `skills-cli` · Skills CLI target: `cursor`. [Website](https://cursor.com/) · [Docs](https://cursor.com/docs/skills)
  - Personal skills at ~/.cursor/skills; project skills; Cloud Agent Sync Skills setting.
- **Windsurf** — `skills-cli` · Skills CLI target: `windsurf`. [Website](https://windsurf.com/) · [Docs](https://docs.windsurf.com/)
  - Skills CLI target. Check current native skill discovery paths and version behavior.
- **Google Antigravity** — `skills-cli` · Skills CLI target: `antigravity`. [Website](https://antigravity.google/) · [Docs](https://antigravity.google/docs)
  - Agent Skills support through shared agent directories and the Skills CLI.
- **Visual Studio Code + GitHub Copilot** — `skills-cli` · Skills CLI target: `github-copilot`. [Website](https://code.visualstudio.com/) · [Docs](https://docs.github.com/en/copilot)
  - Copilot agent skills support; VS Code also hosts Cline, Roo, Kilo, Continue and other extensions.
- **Cline (VS Code extension)** — `skills-cli` · Skills CLI target: `cline`. [Website](https://cline.bot/) · [Docs](https://docs.cline.bot/)
  - Skills CLI target; project/global shared skills directories.
- **Roo Code (VS Code extension)** — `skills-cli` · Skills CLI target: `roo`. [Website](https://roocode.com/) · [Docs](https://docs.roocode.com/features/skills/)
  - Native Agent Skills format; ~/.roo/skills and ~/.agents/skills compatibility.
- **Kilo Code (IDE / CLI)** — `skills-cli` · Skills CLI target: `kilo`. [Website](https://kilo.ai/) · [Docs](https://kilo.ai/docs/customize/skills)
  - Native Agent Skills; ~/.kilo/skills and ~/.agents/skills compatibility.
- **Continue** — `skills-cli` · Skills CLI target: `continue`. [Website](https://continue.dev/) · [Docs](https://docs.continue.dev/)
  - Skills CLI target. Continue also has its own rules/configuration and MCP features.
- **Zed** — `skills-cli` · Skills CLI target: `zed`. [Website](https://zed.dev/) · [Docs](https://zed.dev/docs/)
  - Skills CLI target using shared agent skill locations.
- **Kiro IDE** — `skills-cli`. [Website](https://kiro.dev/) · [Docs](https://kiro.dev/docs/)
  - Kiro IDE and Kiro CLI are separate entries; CLI is explicitly a Skills CLI target.
- **Replit Agent** — `skills-cli` · Skills CLI target: `replit`. [Website](https://replit.com/) · [Docs](https://docs.replit.com/)
  - Skills CLI target; cloud workspace and account-level controls apply.
- **Factory Droid** — `skills-cli` · Skills CLI target: `droid`. [Website](https://factory.ai/) · [Docs](https://docs.factory.ai/)
  - Skills CLI target. Product access may be plan-dependent.
- **Augment Code** — `skills-cli` · Skills CLI target: `augment`. [Website](https://www.augmentcode.com/) · [Docs](https://docs.augmentcode.com/)
  - Skills CLI target.
- **Tabnine CLI** — `skills-cli` · Skills CLI target: `tabnine-cli`. [Website](https://www.tabnine.com/) · [Docs](https://docs.tabnine.com/)
  - Skills CLI target.
- **CodeBuddy** — `skills-cli` · Skills CLI target: `codebuddy`. [Website](https://www.codebuddy.ai/) · [Docs](https://www.codebuddy.ai/)
  - Skills CLI target.
- **Visual Studio Code** — `hosts-agent-extensions`. [Website](https://code.visualstudio.com/) · [Docs](https://code.visualstudio.com/docs)
  - Editor host for GitHub Copilot, Cline, Roo, Kilo, Continue and many other extensions; the extension determines skill support.
- **JetBrains IDEs** — `agent-plugin`. [Website](https://www.jetbrains.com/ides/) · [Docs](https://www.jetbrains.com/help/idea/ai-assistant.html)
  - AI Assistant and Junie plugins; skill support depends on the active agent and plugin.
- **Zencoder** — `skills-cli` · Skills CLI target: `zencoder`. [Website](https://zencoder.ai/) · [Docs](https://docs.zencoder.ai/)
  - Skills CLI target.
- **IBM Bob** — `skills-cli` · Skills CLI target: `bob`. [Website](https://www.ibm.com/think/topics/ai-code-generation) · [Docs](https://www.ibm.com/)
  - Listed by the Skills CLI as a target; verify current distribution and setup.
- **CodeArts Agent** — `skills-cli` · Skills CLI target: `codearts-agent`. [Website](https://www.huaweicloud.com/intl/en-us/product/codearts.html) · [Docs](https://support.huaweicloud.com/intl/en-us/codearts/)
  - Skills CLI target.

## Local / self-hosted model runtimes (not coding agents by themselves)

- **Ollama** — `provider-backend`. [Website](https://ollama.com/) · [Docs](https://docs.ollama.com/)
  - Runs local models. Connect it to an agent such as OpenCode, Qwen Code, Continue, Goose or Aider; Ollama does not itself consume Agent Skills.
- **LM Studio** — `provider-backend`. [Website](https://lmstudio.ai/) · [Docs](https://lmstudio.ai/docs)
  - Local model server/provider. Pair with a coding agent that supports its API; no independent skill loader.
- **llama.cpp** — `provider-backend`. [Website](https://github.com/ggml-org/llama.cpp) · [Docs](https://github.com/ggml-org/llama.cpp/tree/master/examples/server)
  - Inference runtime/server, not a skill-consuming agent.
- **vLLM** — `provider-backend`. [Website](https://vllm.ai/) · [Docs](https://docs.vllm.ai/)
  - Self-hosted inference server; connect a separate coding agent.
- **Docker Model Runner** — `provider-backend`. [Website](https://docs.docker.com/ai/model-runner/) · [Docs](https://docs.docker.com/ai/model-runner/)
  - Local model serving infrastructure, not a skill manager.
- **Jan** — `provider-backend`. [Website](https://jan.ai/) · [Docs](https://jan.ai/docs/)
  - Desktop AI app/local model runtime; connect its local API to an agent. It does not automatically load Agent Skills.
- **Open WebUI** — `provider-backend`. [Website](https://openwebui.com/) · [Docs](https://docs.openwebui.com/)
  - Self-hosted chat UI for model providers; skills are not directly loaded as coding-agent skills.
- **AnythingLLM** — `provider-backend`. [Website](https://anythingllm.com/) · [Docs](https://docs.anythingllm.com/)
  - Desktop/self-hosted AI workspace and RAG app; separate from Agent Skills.
- **GPT4All** — `provider-backend`. [Website](https://www.nomic.ai/gpt4all) · [Docs](https://docs.gpt4all.io/)
  - Local model desktop app; not an Agent Skills host by itself.

## AI workflow builders, agents and automation platforms

- **n8n** — `workflow-connectors`. [Website](https://n8n.io/) · [Docs](https://docs.n8n.io/)
  - Workflow automation platform; use nodes, AI Agent tools and MCP integrations. Does not automatically scan SkillsHub SKILL.md folders.
- **Dify** — `workflow-connectors`. [Website](https://dify.ai/) · [Docs](https://docs.dify.ai/)
  - LLM app and agent workflow platform; use its tools/plugins and API integrations, separate from coding-agent skills.
- **Flowise** — `workflow-connectors`. [Website](https://flowiseai.com/) · [Docs](https://docs.flowiseai.com/)
  - Visual LLM flow builder; separate tool/flow registry, not a native SKILL.md host.
- **Langflow** — `workflow-connectors`. [Website](https://www.langflow.org/) · [Docs](https://docs.langflow.org/)
  - Visual AI workflow builder; connect tool APIs and MCP where supported.
- **ComfyUI** — `workflow-connectors`. [Website](https://www.comfy.org/) · [Docs](https://docs.comfy.org/)
  - Node-based generative media workflow system; not a coding-agent skill host.

## Additional terminal agents and cloud coding agents

- **GitHub Copilot CLI** — `skills-cli` · Skills CLI target: `github-copilot`. [Website](https://github.com/features/copilot/cli) · [Docs](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills)
  - Terminal coding agent. Skill/customization support and path details depend on harness.
- **Amazon Q Developer CLI** — `rules-and-tools`. [Website](https://aws.amazon.com/q/developer/) · [Docs](https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/command-line.html)
  - Terminal agent with project context and tool integrations; do not assume native Agent Skills support.
- **Open Interpreter** — `agent-runtime`. [Website](https://github.com/OpenInterpreter/open-interpreter) · [Docs](https://docs.openinterpreter.com/)
  - Local computer-control and code execution agent. Review execution permissions; not a universal SKILL.md host.
- **Plandex** — `context-and-plans`. [Website](https://plandex.ai/) · [Docs](https://docs.plandex.ai/)
  - Terminal coding agent focused on large tasks and planning; check current skill support.
- **Mentat** — `repo-context`. [Website](https://github.com/AbanteAI/mentat) · [Docs](https://github.com/AbanteAI/mentat)
  - Open-source terminal coding agent; integration via project context rather than assumed native skills.
- **Sourcegraph Cody** — `ide-extension`. [Website](https://sourcegraph.com/cody) · [Docs](https://sourcegraph.com/docs/cody)
  - IDE assistant and code search. Skill support depends on current host and extension integration.
- **Google Jules** — `cloud-agent`. [Website](https://jules.google/) · [Docs](https://jules.google/docs)
  - Cloud coding agent. Local shared folders are not automatically available to remote sessions.
- **Claude Code on the web** — `cloud-agent`. [Website](https://claude.ai/code) · [Docs](https://code.claude.com/docs/en/overview)
  - Cloud-hosted Claude Code sessions; local SkillsHub folder needs repository or platform-specific sync.
- **Codex Cloud** — `cloud-agent`. [Website](https://openai.com/codex/) · [Docs](https://learn.chatgpt.com/docs/customization/overview)
  - Cloud coding agent; repository and account-level skills distribution differ from local CLI paths.
- **Devin** — `cloud-agent`. [Website](https://devin.ai/) · [Docs](https://docs.devin.ai/)
  - Hosted autonomous software engineering agent; verify its current knowledge and tool customization options.
- **OpenHands Cloud** — `cloud-agent`. [Website](https://app.all-hands.dev/) · [Docs](https://docs.all-hands.dev/)
  - Hosted agent service; local SkillsHub requires explicit repository or workspace transfer.

## Additional IDEs and editor integrations

- **Eclipse IDE** — `hosts-agent-plugins`. [Website](https://eclipseide.org/) · [Docs](https://eclipse.org/ide/)
  - IDE host; agent skill capability is determined by installed plugin.
- **Visual Studio** — `hosts-agent-plugins`. [Website](https://visualstudio.microsoft.com/) · [Docs](https://learn.microsoft.com/en-us/visualstudio/)
  - IDE host for AI coding extensions and Copilot customization.
- **Neovim + CodeCompanion** — `editor-plugin`. [Website](https://github.com/olimorris/codecompanion.nvim) · [Docs](https://codecompanion.olimorris.dev/)
  - Neovim AI assistant plugin; use instruction/context or MCP adapters, not assumed native SKILL.md loader.
- **Neovim + Avante** — `editor-plugin`. [Website](https://github.com/yetone/avante.nvim) · [Docs](https://github.com/yetone/avante.nvim)
  - Neovim coding assistant plugin; integration depends on plugin configuration.
- **Emacs + gptel** — `editor-plugin`. [Website](https://github.com/karthink/gptel) · [Docs](https://github.com/karthink/gptel)
  - Emacs LLM client; skills require prompt/context adaptation.
- **Void** — `editor-native`. [Website](https://voideditor.com/) · [Docs](https://github.com/voideditor/void)
  - Open-source AI code editor. Check current maintenance and supported integrations before adopting.
- **PearAI** — `editor-native`. [Website](https://trypear.ai/) · [Docs](https://docs.trypear.ai/)
  - AI code editor; verify current project status and skill interoperability.
- **Tabby** — `provider-backend`. [Website](https://tabby.tabbyml.com/) · [Docs](https://tabby.tabbyml.com/docs/)
  - Self-hosted coding assistant; pair with a skills-capable host for shared skill instructions.
- **Zed Agent Panel** — `native-agent-features`. [Website](https://zed.dev/) · [Docs](https://zed.dev/docs/ai/agent-panel)
  - Editor with built-in agent features; validate skill support and native location for current version.

## Agent frameworks, orchestration and memory systems

- **OpenAI Agents SDK** — `framework-tools-and-adapters`. [Website](https://openai.github.io/openai-agents-python/) · [Docs](https://openai.github.io/openai-agents-python/)
  - Python framework for multi-agent orchestration and tools.
- **Google Agent Development Kit (ADK)** — `framework-tools-and-adapters`. [Website](https://google.github.io/adk-docs/) · [Docs](https://google.github.io/adk-docs/)
  - Framework for building agents and tool integrations.
- **AWS Strands Agents** — `framework-tools-and-adapters`. [Website](https://strandsagents.com/) · [Docs](https://strandsagents.com/latest/documentation/)
  - Open-source SDK for model-driven agents and tools.
- **LangChain** — `framework-tools-and-adapters`. [Website](https://www.langchain.com/) · [Docs](https://python.langchain.com/docs/introduction/)
  - Agent and LLM application framework; tools and integrations are separate from SKILL.md.
- **LangGraph** — `framework-tools-and-adapters`. [Website](https://www.langchain.com/langgraph) · [Docs](https://docs.langchain.com/oss/python/langgraph/overview)
  - Stateful graph-based agent orchestration.
- **CrewAI** — `framework-tools-and-adapters`. [Website](https://www.crewai.com/) · [Docs](https://docs.crewai.com/)
  - Role-based multi-agent orchestration and tool ecosystem.
- **Microsoft Agent Framework** — `framework-tools-and-adapters`. [Website](https://github.com/microsoft/agent-framework) · [Docs](https://learn.microsoft.com/en-us/agent-framework/)
  - Microsoft agent development framework and skills concepts.
- **Agno** — `framework-tools-and-adapters`. [Website](https://www.agno.com/) · [Docs](https://docs.agno.com/)
  - Agent framework and runtime.
- **PydanticAI** — `framework-tools-and-adapters`. [Website](https://ai.pydantic.dev/) · [Docs](https://ai.pydantic.dev/)
  - Python agent framework with typed tools and dependencies.
- **Hugging Face smolagents** — `framework-tools-and-adapters`. [Website](https://github.com/huggingface/smolagents) · [Docs](https://huggingface.co/docs/smolagents/)
  - Lightweight agent framework.
- **LlamaIndex** — `framework-tools-and-adapters`. [Website](https://www.llamaindex.ai/) · [Docs](https://docs.llamaindex.ai/)
  - Data and agent framework for retrieval and workflows.
- **Mastra** — `framework-tools-and-adapters`. [Website](https://mastra.ai/) · [Docs](https://mastra.ai/docs)
  - TypeScript agent framework and workflows.
- **Vercel AI SDK** — `framework-tools-and-adapters`. [Website](https://ai-sdk.dev/) · [Docs](https://ai-sdk.dev/docs/introduction)
  - TypeScript SDK for AI-enabled apps and agents.
- **Semantic Kernel** — `framework-tools-and-adapters`. [Website](https://github.com/microsoft/semantic-kernel) · [Docs](https://learn.microsoft.com/en-us/semantic-kernel/)
  - Microsoft SDK for agent and AI integrations.
- **Haystack** — `framework-tools-and-adapters`. [Website](https://haystack.deepset.ai/) · [Docs](https://docs.haystack.deepset.ai/)
  - RAG and agent pipelines.
- **DSPy** — `framework-tools-and-adapters`. [Website](https://dspy.ai/) · [Docs](https://dspy.ai/)
  - Programming and optimization framework for LM pipelines.
- **AutoGen** — `framework-tools-and-adapters`. [Website](https://github.com/microsoft/autogen) · [Docs](https://microsoft.github.io/autogen/)
  - Multi-agent framework; maintenance status and successor guidance should be checked before starting new projects.
- **OpenClaw** — `framework-tools-and-adapters`. [Website](https://openclaw.ai/) · [Docs](https://docs.openclaw.ai/)
  - Personal agent ecosystem with skills; assess extension privileges and source trust.
- **Letta** — `framework-tools-and-adapters`. [Website](https://www.letta.com/) · [Docs](https://docs.letta.com/)
  - Agent runtime focused on persistent memory.
- **Mem0** — `framework-tools-and-adapters`. [Website](https://mem0.ai/) · [Docs](https://docs.mem0.ai/)
  - Memory layer for AI agents; not a skill registry.
- **Graphiti** — `framework-tools-and-adapters`. [Website](https://github.com/getzep/graphiti) · [Docs](https://github.com/getzep/graphiti)
  - Temporal knowledge graph memory for agents.
- **Cognee** — `framework-tools-and-adapters`. [Website](https://www.cognee.ai/) · [Docs](https://docs.cognee.ai/)
  - Knowledge and memory infrastructure for agents.

## MCP, integration, evaluation and observability infrastructure

- **FastMCP** — `tools-or-platform-not-skill-host`. [Website](https://gofastmcp.com/) · [Docs](https://gofastmcp.com/)
  - Framework for creating MCP servers and clients.
- **MCP Inspector** — `tools-or-platform-not-skill-host`. [Website](https://github.com/modelcontextprotocol/inspector) · [Docs](https://github.com/modelcontextprotocol/inspector)
  - Official MCP inspector for debugging and testing servers.
- **mcp-use** — `tools-or-platform-not-skill-host`. [Website](https://mcp-use.com/) · [Docs](https://mcp-use.com/)
  - MCP client and agent tooling.
- **Composio** — `tools-or-platform-not-skill-host`. [Website](https://composio.dev/) · [Docs](https://docs.composio.dev/)
  - Managed integrations for tools and services; scope and credentials must be limited.
- **Pipedream** — `tools-or-platform-not-skill-host`. [Website](https://pipedream.com/) · [Docs](https://pipedream.com/docs/)
  - API integrations and MCP for agents.
- **Zapier MCP** — `tools-or-platform-not-skill-host`. [Website](https://zapier.com/mcp) · [Docs](https://zapier.com/mcp)
  - MCP bridge to Zapier actions.
- **Activepieces** — `tools-or-platform-not-skill-host`. [Website](https://www.activepieces.com/) · [Docs](https://www.activepieces.com/docs)
  - Open-source workflow automation and integrations.
- **Pydantic Logfire** — `tools-or-platform-not-skill-host`. [Website](https://logfire.pydantic.dev/) · [Docs](https://logfire.pydantic.dev/docs/)
  - Observability for Python applications and agents.
- **Langfuse** — `tools-or-platform-not-skill-host`. [Website](https://langfuse.com/) · [Docs](https://langfuse.com/docs)
  - Tracing, evaluation and monitoring for LLM applications.
- **Arize Phoenix** — `tools-or-platform-not-skill-host`. [Website](https://phoenix.arize.com/) · [Docs](https://arize.com/docs/phoenix)
  - Open-source tracing and evaluation for AI apps.
- **Promptfoo** — `tools-or-platform-not-skill-host`. [Website](https://www.promptfoo.dev/) · [Docs](https://www.promptfoo.dev/docs/)
  - LLM evals, red-teaming and prompt testing.
- **Ragas** — `tools-or-platform-not-skill-host`. [Website](https://docs.ragas.io/) · [Docs](https://docs.ragas.io/)
  - Evaluation framework for retrieval and agentic applications.

## Terminal emulators and shell hosts (not agents)

- **Windows Terminal** — `terminal-host-only`. [Website](https://aka.ms/terminal) · [Docs](https://learn.microsoft.com/en-us/windows/terminal/)
  - Terminal host only; does not itself load skills.
- **WezTerm** — `terminal-host-only`. [Website](https://wezfurlong.org/wezterm/) · [Docs](https://wezfurlong.org/wezterm/)
  - Terminal emulator; host for CLI agents.
- **Ghostty** — `terminal-host-only`. [Website](https://ghostty.org/) · [Docs](https://ghostty.org/docs)
  - Terminal emulator; host for CLI agents.
- **Tabby Terminal** — `terminal-host-only`. [Website](https://tabby.sh/) · [Docs](https://tabby.sh/)
  - Terminal emulator; not the Tabby coding assistant.
- **Rio Terminal** — `terminal-host-only`. [Website](https://rioterm.com/) · [Docs](https://rioterm.com/)
  - Terminal emulator; not an agent or skill host.
- **Hyper** — `terminal-host-only`. [Website](https://hyper.is/) · [Docs](https://hyper.is/)
  - Terminal emulator built on web technologies.

## Additional model providers, runtimes and model hubs

- **Ollama** — `provider-or-runtime`. [Website](https://ollama.com/) · [Docs](https://docs.ollama.com/)
  - Local model runtime; connect to skills-capable agents.
- **MLX** — `provider-or-runtime`. [Website](https://github.com/ml-explore/mlx) · [Docs](https://ml-explore.github.io/mlx/build/html/index.html)
  - Apple Silicon ML framework, not a skill host.
- **LocalAI** — `provider-or-runtime`. [Website](https://localai.io/) · [Docs](https://localai.io/docs/)
  - Self-hosted OpenAI-compatible inference API.
- **SGLang** — `provider-or-runtime`. [Website](https://github.com/sgl-project/sglang) · [Docs](https://docs.sglang.ai/)
  - High-performance LLM serving runtime.
- **OpenRouter** — `provider-or-runtime`. [Website](https://openrouter.ai/) · [Docs](https://openrouter.ai/docs)
  - Hosted model/API router, not a local runtime or skill host.
- **Hugging Face Hub** — `provider-or-runtime`. [Website](https://huggingface.co/) · [Docs](https://huggingface.co/docs/hub)
  - Models, datasets and Spaces; review model and dataset terms.

## AI desktop assistants, research and knowledge applications

- **Claude Desktop / Claude App** — `account-directory-ui`. [Website](https://claude.ai/download) · [Docs](https://support.claude.com/en/articles/14328846-browse-skills-connectors-and-plugins-in-one-directory)
  - Unified Skills, Connectors and Plugins directory; skills imported/managed in the account UI; no general local filesystem sync.
- **Claude Cowork** — `claude-account-plugins-and-connector-ui`. [Website](https://claude.ai/download) · [Docs](https://support.claude.com/)
  - Claude desktop workspace/agent workflow; check plan and feature availability. Shares eligible account-level plugins and skills according to current docs.
- **ChatGPT Desktop / Work** — `account-workspace-ui`. [Website](https://chatgpt.com/) · [Docs](https://help.openai.com/)
  - Desktop assistant and work surface; do not confuse workspace capabilities with local filesystem skill discovery.
- **Google Gemini App** — `account-app-ui`. [Website](https://gemini.google.com/) · [Docs](https://support.google.com/gemini/)
  - Consumer assistant; skill integration is not equivalent to Gemini CLI Agent Skills.
- **Google NotebookLM** — `source-notebook-workspace`. [Website](https://notebooklm.google/) · [Docs](https://support.google.com/notebooklm/)
  - Source-grounded research notebooks; not a coding-agent skill host.
- **Perplexity** — `web-research-ui`. [Website](https://www.perplexity.ai/) · [Docs](https://www.perplexity.ai/help-center)
  - Search/research assistant; use as research tool, not a local SKILL.md host.
- **Google AI Studio** — `model-api-workbench`. [Website](https://aistudio.google.com/) · [Docs](https://ai.google.dev/gemini-api/docs/)
  - Model prototyping and API key management; not a local skills manager.
- **Hugging Face Hub** — `hf-cli-and-agent-skills`. [Website](https://huggingface.co/) · [Docs](https://huggingface.co/docs/hub/agents-skills)
  - Hosts models, datasets, Spaces and first-party Agent Skills; use hf skills add.

## AI app builders and prompt-to-product development platforms

- **Lovable** — `platform-project-context`. [Website](https://lovable.dev/) · [Docs](https://docs.lovable.dev/)
  - Prompt-to-app builder; integrate with GitHub and exported project-level agent instructions where available.
- **Bolt.new** — `platform-project-context`. [Website](https://bolt.new/) · [Docs](https://support.bolt.new/)
  - Browser-based app builder; its own project context and integrations are not global local skills.
- **v0 by Vercel** — `platform-project-context`. [Website](https://v0.app/) · [Docs](https://v0.app/docs)
  - UI/app generation platform; generated repository can use Agent Skills via supported local agent.
- **Replit Agent** — `platform-project-context`. [Website](https://replit.com/) · [Docs](https://docs.replit.com/)
  - Cloud development environment and agent; project-local files and available connectors determine integration.
- **Firebase Studio** — `ide-agent-customizations`. [Website](https://firebase.studio/) · [Docs](https://firebase.google.com/docs/studio)
  - Cloud development workspace; skill support depends on its underlying agent/harness version.
- **Base44** — `platform-only`. [Website](https://base44.com/) · [Docs](https://base44.com/)
  - Cloud app builder; not a general-purpose local skills folder host.
- **Emergent** — `platform-only`. [Website](https://emergent.sh/) · [Docs](https://emergent.sh/)
  - Prompt-driven full-stack app builder; import/export and agent customization are product-specific.
- **Tempo** — `platform-project-context`. [Website](https://tempo.new/) · [Docs](https://tempo.new/)
  - AI app development platform; use exported repository context for local agents.
- **Builder.io Visual Copilot** — `platform-plugin`. [Website](https://www.builder.io/) · [Docs](https://www.builder.io/c/docs)
  - AI-powered UI and content development tools; integrate via editor/SDK, not as a generic skills host.

## Browser automation and computer-use agent frameworks

- **Browser Use** — `python-sdk-and-agent-tools`. [Website](https://browser-use.com/) · [Docs](https://docs.browser-use.com/)
  - Browser automation framework; can be instructed by skills but does not itself provide universal SKILL.md discovery.
- **Stagehand** — `typescript-sdk-and-mcp`. [Website](https://stagehand.dev/) · [Docs](https://docs.stagehand.dev/)
  - Browser automation framework with natural-language and Playwright controls.
- **Browserbase** — `api-and-mcp`. [Website](https://www.browserbase.com/) · [Docs](https://docs.browserbase.com/)
  - Hosted browser infrastructure for agents; permissions, sessions and data access require review.
- **Playwright** — `cli-mcp-and-sdk`. [Website](https://playwright.dev/) · [Docs](https://playwright.dev/docs/intro)
  - Browser automation library; skills can document testing patterns and use its installed tools.
- **Playwright MCP** — `mcp-config`. [Website](https://github.com/microsoft/playwright-mcp) · [Docs](https://github.com/microsoft/playwright-mcp)
  - MCP server exposing browser automation; review browser permissions and execution context.
- **Browser MCP** — `mcp-config`. [Website](https://browsermcp.io/) · [Docs](https://docs.browsermcp.io/)
  - Browser control integration; review local browser access and permissions.
- **BrowserGym** — `python-sdk`. [Website](https://github.com/ServiceNow/BrowserGym) · [Docs](https://github.com/ServiceNow/BrowserGym)
  - Research benchmark and environment for browser agents, not a desktop skill manager.

## Additional agent runtimes, memory systems and agent development tools

- **Pydantic AI** — `python-sdk`. [Website](https://ai.pydantic.dev/) · [Docs](https://ai.pydantic.dev/)
  - Python framework for production AI agents and tool integrations.
- **AutoGen Studio** — `framework-workspace`. [Website](https://microsoft.github.io/autogen/) · [Docs](https://microsoft.github.io/autogen/stable/)
  - Multi-agent framework and development UI; framework prompts/tools are distinct from Agent Skills.
- **OpenAI Agents SDK** — `python-js-sdk`. [Website](https://openai.github.io/openai-agents-python/) · [Docs](https://openai.github.io/openai-agents-python/)
  - Build custom agents; can consume SkillsHub files if developer adds an explicit skill-loader/tool.
- **Google Agent Development Kit** — `python-js-java-sdk`. [Website](https://google.github.io/adk-docs/) · [Docs](https://google.github.io/adk-docs/)
  - Build and orchestrate agents; separate from Gemini CLI local skills.
- **AWS Strands Agents** — `python-js-sdk`. [Website](https://strandsagents.com/) · [Docs](https://strandsagents.com/latest/documentation/)
  - Agent SDK for model/tool workflows; add SkillsHub integration in the application layer.
- **Letta** — `api-and-sdk`. [Website](https://www.letta.com/) · [Docs](https://docs.letta.com/)
  - Stateful agents and memory; not a generic SKILL.md marketplace.
- **Mem0** — `api-and-sdk`. [Website](https://mem0.ai/) · [Docs](https://docs.mem0.ai/)
  - Memory layer for agents; complementary to local SkillsHub feedback and catalog.

## AI code review, repository intelligence and code quality

- **CodeRabbit** — `pull-request-review`. [Website](https://coderabbit.ai/) · [Docs](https://docs.coderabbit.ai/)
  - AI pull-request review and codebase analysis; not a general-purpose shared Agent Skills host.
- **Qodo** — `ide-and-pull-request`. [Website](https://www.qodo.ai/) · [Docs](https://docs.qodo.ai/)
  - AI code review and test generation; agent integration and skill loading are separate concerns.
- **Greptile** — `repository-analysis`. [Website](https://greptile.com/) · [Docs](https://docs.greptile.com/)
  - AI codebase understanding and pull-request review; not a shared skills directory consumer.
- **Graphite** — `pull-request-workflow`. [Website](https://graphite.dev/) · [Docs](https://graphite.dev/docs)
  - Stacked pull requests and AI review workflows; not a generic Agent Skills host.
- **Snyk Code** — `ide-and-ci`. [Website](https://snyk.io/product/snyk-code/) · [Docs](https://docs.snyk.io/)
  - Static application security testing; not a skill-loading coding agent.
- **SonarQube** — `ide-and-ci`. [Website](https://www.sonarsource.com/products/sonarqube/) · [Docs](https://docs.sonarsource.com/sonarqube/)
  - Code quality and security analysis; not a general Agent Skills host.
- **Codacy** — `ide-and-ci`. [Website](https://www.codacy.com/) · [Docs](https://docs.codacy.com/)
  - Code quality and security automation; skills are not natively shared through SkillsHub.

## Model APIs, inference platforms and model providers

- **OpenAI API Platform** — `api-provider-only`. [Website](https://platform.openai.com/) · [Docs](https://platform.openai.com/docs/)
  - Model API and developer platform; does not itself consume local Agent Skills.
- **Anthropic Console** — `api-provider-only`. [Website](https://console.anthropic.com/) · [Docs](https://docs.anthropic.com/)
  - Claude API console and model access; distinct from Claude Desktop and Claude Code skill support.
- **Together AI** — `api-provider-only`. [Website](https://www.together.ai/) · [Docs](https://docs.together.ai/)
  - Hosted inference for open models; connect through supported coding agents.
- **Fireworks AI** — `api-provider-only`. [Website](https://fireworks.ai/) · [Docs](https://docs.fireworks.ai/)
  - Hosted model inference and API provider; skill loading belongs to the client agent.
- **GroqCloud** — `api-provider-only`. [Website](https://groq.com/) · [Docs](https://console.groq.com/docs/overview)
  - Fast hosted inference API; does not directly manage Agent Skills.
- **DeepInfra** — `api-provider-only`. [Website](https://deepinfra.com/) · [Docs](https://deepinfra.com/docs)
  - Hosted inference provider for open models; configure in supported clients.
- **Replicate** — `api-provider-only`. [Website](https://replicate.com/) · [Docs](https://replicate.com/docs)
  - Hosted model and workflow execution platform; not an agent skill host.
- **Cerebras Inference** — `api-provider-only`. [Website](https://www.cerebras.ai/) · [Docs](https://inference-docs.cerebras.ai/)
  - Hosted inference service; model/API provider rather than skill manager.
- **SiliconFlow** — `api-provider-only`. [Website](https://siliconflow.com/) · [Docs](https://docs.siliconflow.com/)
  - Model API and inference platform; not a skill-consuming agent.
- **Novita AI** — `api-provider-only`. [Website](https://novita.ai/) · [Docs](https://novita.ai/docs)
  - Model inference and GPU platform; skill support depends on connected client.

## Additional AI desktop clients and self-hosted chat interfaces

- **Msty** — `model-runtime-client`. [Website](https://msty.app/) · [Docs](https://docs.msty.app/)
  - Desktop AI workspace for local and cloud model providers; not a general Agent Skills host.
- **LibreChat** — `model-runtime-client`. [Website](https://www.librechat.ai/) · [Docs](https://www.librechat.ai/docs)
  - Open-source self-hosted AI chat interface with tools and integrations; skills are not automatically the same as coding-agent skills.
- **LobeChat** — `model-runtime-client`. [Website](https://lobehub.com/) · [Docs](https://lobehub.com/docs)
  - AI chat client and plugin/tool ecosystem; not a generic SKILL.md consumer.
- **TypingMind** — `model-runtime-client`. [Website](https://www.typingmind.com/) · [Docs](https://docs.typingmind.com/)
  - Multi-model chat UI and agent capabilities; app-specific agents/tools differ from shared local skills.
- **Poe** — `hosted-app`. [Website](https://poe.com/) · [Docs](https://creator.poe.com/)
  - Hosted multi-model bot platform; no direct shared local skills-folder adapter.
- **AnythingLLM Desktop** — `model-runtime-client`. [Website](https://anythingllm.com/) · [Docs](https://docs.anythingllm.com/)
  - Desktop/local knowledge and agent workspace; not a direct shared SKILL.md loader by default.

## More automation, integration and agent workflow platforms

- **Make** — `api-and-workflows`. [Website](https://www.make.com/) · [Docs](https://www.make.com/en/help)
  - Visual automation and integrations; can connect agent workflows but does not natively share Agent Skills.
- **Zapier** — `api-and-mcp`. [Website](https://zapier.com/) · [Docs](https://docs.zapier.com/)
  - Workflow automation and MCP offerings; tool integrations are separate from SKILL.md.
- **Relay.app** — `api-and-workflows`. [Website](https://www.relay.app/) · [Docs](https://www.relay.app/docs)
  - AI workflow automation platform; connector actions are distinct from local Agent Skills.

## Skill discovery, package managers and cross-agent distribution tools

- **Vercel Skills CLI** — `skill-installer`. [Website](https://github.com/vercel-labs/skills) · [Docs](https://github.com/vercel-labs/skills#readme)
  - Cross-agent installer and discovery CLI; integrates skill folders with many coding agents.
- **OpenSkills** — `skill-installer`. [Website](https://github.com/numman-ali/openskills) · [Docs](https://github.com/numman-ali/openskills#readme)
  - Universal skill loader for compatible agents; evaluate its current support list and update model.
- **Hugging Face Skills CLI** — `skill-installer`. [Website](https://huggingface.co/docs/hub/agents-skills) · [Docs](https://huggingface.co/docs/hub/agents-skills)
  - Official HF Agent Skills CLI and repository distribution path.
- **MetaHub CLI** — `external-skill-installer`. [Website](https://registry.metahub.ai/) · [Docs](https://registry.metahub.ai/)
  - Third-party cross-harness skill/plugin/MCP registry; optional alternative, review trust, telemetry, license and pinning.

## AI creative: image, video, voice, music and editing

- **Higgsfield** — `hosted-app-no-shared-agent-skills`. [Website](https://higgsfield.ai/) · [Docs](https://higgsfield.ai/)
  - AI image/video creation workspace with multiple generation models and creative production tools. Not a generic local Agent Skills directory.
- **Runway** — `hosted-app-no-shared-agent-skills`. [Website](https://runwayml.com/) · [Docs](https://help.runwayml.com/)
  - AI video generation and editing platform; not a coding-agent skills host. Not a generic local Agent Skills directory.
- **Kling AI** — `hosted-app-no-shared-agent-skills`. [Website](https://klingai.com/) · [Docs](https://klingai.com/)
  - AI image and video generation platform; skill folders do not install into this app. Not a generic local Agent Skills directory.
- **Google Flow** — `hosted-app-no-shared-agent-skills`. [Website](https://labs.google/fx/tools/flow) · [Docs](https://labs.google/fx/tools/flow)
  - Google AI filmmaking and video creation product; separate from Gemini CLI skills. Not a generic local Agent Skills directory.
- **Luma Dream Machine** — `hosted-app-no-shared-agent-skills`. [Website](https://lumalabs.ai/dream-machine) · [Docs](https://lumalabs.ai/)
  - AI video and visual generation platform. Not a generic local Agent Skills directory.
- **Pika** — `hosted-app-no-shared-agent-skills`. [Website](https://pika.art/) · [Docs](https://pika.art/)
  - AI video generation and editing platform. Not a generic local Agent Skills directory.
- **HeyGen** — `hosted-app-no-shared-agent-skills`. [Website](https://www.heygen.com/) · [Docs](https://docs.heygen.com/)
  - AI avatar, presenter video and localization platform. Not a generic local Agent Skills directory.
- **Synthesia** — `hosted-app-no-shared-agent-skills`. [Website](https://www.synthesia.io/) · [Docs](https://docs.synthesia.io/)
  - AI avatar and business video creation platform. Not a generic local Agent Skills directory.
- **ElevenLabs** — `hosted-app-no-shared-agent-skills`. [Website](https://elevenlabs.io/) · [Docs](https://elevenlabs.io/docs)
  - Voice generation, speech and audio tools. Not a generic local Agent Skills directory.
- **Adobe Firefly** — `hosted-app-no-shared-agent-skills`. [Website](https://firefly.adobe.com/) · [Docs](https://helpx.adobe.com/firefly.html)
  - Adobe generative image, video and creative tools. Not a generic local Agent Skills directory.
- **Canva Magic Studio** — `hosted-app-no-shared-agent-skills`. [Website](https://www.canva.com/magic/) · [Docs](https://www.canva.com/)
  - AI-assisted design, image, video and presentation workflow. Not a generic local Agent Skills directory.
- **Midjourney** — `hosted-app-no-shared-agent-skills`. [Website](https://www.midjourney.com/) · [Docs](https://docs.midjourney.com/)
  - AI image generation and visual exploration platform. Not a generic local Agent Skills directory.
- **Krea** — `hosted-app-no-shared-agent-skills`. [Website](https://www.krea.ai/) · [Docs](https://www.krea.ai/)
  - AI image, video and creative generation workspace. Not a generic local Agent Skills directory.
- **PixVerse** — `hosted-app-no-shared-agent-skills`. [Website](https://pixverse.ai/) · [Docs](https://pixverse.ai/)
  - AI video generation and creative effects platform. Not a generic local Agent Skills directory.
- **Suno** — `hosted-app-no-shared-agent-skills`. [Website](https://suno.com/) · [Docs](https://suno.com/)
  - AI music generation platform; not a coding-agent skills host. Not a generic local Agent Skills directory.
- **Descript** — `hosted-app-no-shared-agent-skills`. [Website](https://www.descript.com/) · [Docs](https://help.descript.com/)
  - AI-assisted audio/video editing, transcription and publishing. Not a generic local Agent Skills directory.
- **Figma AI** — `hosted-app-no-shared-agent-skills`. [Website](https://www.figma.com/ai/) · [Docs](https://help.figma.com/)
  - AI-assisted interface design and product workflows. Not a generic local Agent Skills directory.
- **Gamma** — `hosted-app-no-shared-agent-skills`. [Website](https://gamma.app/) · [Docs](https://help.gamma.app/)
  - AI presentation, document and web-page creation. Not a generic local Agent Skills directory.
- **CapCut** — `hosted-app-no-shared-agent-skills`. [Website](https://www.capcut.com/) · [Docs](https://www.capcut.com/)
  - Video editing product with AI media features. Not a generic local Agent Skills directory.
- **Sora (discontinued)** — `discontinued-no-current-integration` · **discontinued**. [Website](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation) · [Docs](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation)
  - OpenAI states the Sora web/app experiences ended April 26, 2026 and the API ended September 24, 2026. Included for lifecycle/history awareness only; not an active integration.
