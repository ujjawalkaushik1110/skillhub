# GitHub repository settings

The publisher applies these settings to `ujjawalkaushik1110/skillhub` using GitHub CLI:

- **Description:** A local-first hub to discover, review, organize and share AI Agent Skills across coding agents, terminals, IDEs and AI tools.
- **Homepage:** https://github.com/ujjawalkaushik1110/skillhub
- **Default branch:** `main` (or the repository's current default branch during initial synchronization)
- **Topics:** `agent-skills`, `ai-agents`, `ai-coding`, `skills-manager`, `claude-code`, `openai-codex`, `qwen-code`, `gemini-cli`, `opencode`, `mcp`

The `PUBLISH_TO_GITHUB.bat` script uses `gh auth login` for browser-based authentication and `gh auth setup-git` to configure Git's credential integration. It never asks for or stores a personal access token in a file.

The script stages only files not excluded by `.gitignore`, runs Python compilation and unit tests, checks common secret patterns, preserves remote history, commits and pushes the target branch. It does not force-push.
