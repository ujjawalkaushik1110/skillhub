---
name: skillshub-contributor-guide
description: Explain how to add, review, document, and maintain skills in this local SkillsHub repository. Use when modifying SkillsHub sources, validating imported skills, or contributing a custom skill.
---

# SkillsHub Contributor Guide

## Workflow

1. Put a custom skill in its own folder under `skills/` with a `SKILL.md` file.
2. Include YAML frontmatter with a unique lowercase `name` and a clear `description`.
3. Keep instructions focused on one job. Move lengthy material to `references/` and reusable files to `assets/`; add scripts only when necessary.
4. Document any required tools, environment assumptions, and side effects. Never ask an agent to expose credentials or silently run destructive actions.
5. For imported skills, preserve upstream provenance and check licenses. Do not edit generated folders without understanding that `sync` rebuilds SkillsHub-managed folders.
6. Before installing a new or changed skill, review its instructions and bundled code. `python scripts/skillshub.py audit` is only a heuristic scan, not a safety guarantee.

## Quality checks

- Does the description say exactly when the skill should activate?
- Are dependencies and inputs explicit?
- Are file paths relative rather than machine-specific?
- Does the skill avoid unnecessary tool permissions and unrelated instructions?
- Are outputs and failure conditions clear?
