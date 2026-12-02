# Security Policy

## Reporting a vulnerability

Please do not publish exploitable vulnerabilities, access tokens, private URLs, credentials or sensitive files in a public issue.

Use GitHub's **Private vulnerability reporting** feature for this repository when it is enabled. If private reporting is unavailable, contact the repository owner through a private channel before sharing technical details.

## Security model

SkillsHub downloads third-party skill repositories and metadata. Downloaded skills, scripts, MCP servers, plugins, agent hooks and model configuration files are untrusted content until reviewed.

- SkillsHub does not execute third-party skill code as part of ordinary discovery or synchronization.
- New registry snapshots are kept in quarantine until explicitly reviewed and promoted.
- Static security checks are heuristic and cannot prove that a skill is safe.
- Do not commit API keys, personal access tokens, `.env` files, SSH keys, local logs, private skill collections or downloaded repository working trees.
- Review each upstream license and provenance before redistribution or commercial use.
- Report suspected malicious skills with their exact upstream URL and commit SHA when possible; do not attach secrets.
