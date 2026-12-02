# Contributing to SkillsHub

Thanks for helping improve SkillsHub.

## Before opening a pull request

1. Keep Agent Skills, agent rules, MCP servers, plugins, extensions and workflow integrations clearly distinguished.
2. Include authoritative source URLs and indicate whether a source is an API, Git repository, marketplace page or documentation-only directory.
3. Do not label a tool as supporting shared `SKILL.md` folders unless its official documentation supports that integration.
4. Preserve upstream attribution and license information. Do not copy third-party skill content into this repository without checking its license.
5. Never add credentials, `.env` files, local feedback, logs, downloaded repository working trees or private skill content.
6. Add or update offline tests for changes to catalog parsing, installation or safety behavior.

## Run tests locally

```powershell
py -3 -m compileall -q scripts
py -3 -m unittest discover -s tests -p "test_*.py" -v
```

## Pull requests

Describe the problem, the approach, the files changed, tests run and any source/license implications. Avoid committing generated local data unless it is intentionally part of a reviewed public catalog.
