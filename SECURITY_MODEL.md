# SkillsHub Security Model

## Default-deny behavior

- Discovery records metadata and candidate Git repositories. It does not execute skills, shell scripts, hooks, MCP servers or extension code.
- Git sources are shallow-cloned; the importer copies regular files only, excludes symlinks and common dependency/build folders, and validates SKILL.md metadata.
- skills.sh API snapshots are written to `incoming/skills-sh/` quarantine, never silently placed in the active skill library.
- Promoting an incoming snapshot requires an explicit folder name and `--apply`.
- Agent installation is a separate explicit command. Scheduled sync never installs new discoveries into agents.
- MCP registry sync saves metadata only. It does not launch an MCP server, request OAuth permissions, or write credentials.
- The shared-folder link command is dry-run by default and refuses to replace an existing `~/.agents/skills` directory.
- SkillsHub self-update requires a user-specified GitHub repository and a separate `--apply`; it backs up replaced files.

## Required human review

Before installing a skill, plugin, extension, or MCP server, inspect: source owner and repository history; license at repository and package level; scripts, binaries and dependencies; network access; file-system scope; credential/environment-variable access; hooks; update policy; and whether it is maintained.

## Scanner limitations

`audit` is a heuristic text scan. It can have false positives and false negatives and is not antivirus, sandboxing, static application security testing, or a proof of safety. A clean report does not make a package safe.

## Least privilege

- Do not give agents broad administrator rights just to install skills.
- Prefer isolated projects, containers or VMs for testing unfamiliar skills and MCP servers.
- Use read-only or minimum OAuth scopes whenever possible.
- Never paste API keys, passwords, private keys or confidential data into skill feedback notes, skill files or logs.
- Pin versions or record hashes for production use; review changes before enabling auto-update.

## Licenses

Public visibility does not mean open source. Do not redistribute third-party content without a license that permits it. The MIT license supplied with SkillsHub covers only original manager code and original package documentation.
