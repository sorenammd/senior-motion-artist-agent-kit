# Authoring Skills

Every skill in this kit follows the open Agent Skills folder convention:

```text
skills/<kebab-case-name>/
  SKILL.md          # Required: YAML frontmatter + procedural workflow
  references/       # Optional: long docs loaded only when needed
  scripts/          # Optional: deterministic helper scripts
  assets/           # Optional: small reusable templates
```

## Required frontmatter

```yaml
---
name: my-motion-skill
description: Use when <specific trigger condition and concrete task outcome>.
---
```

Rules enforced by `python3 -m motion_artist_kit validate`:

1. `name` is lowercase kebab-case and matches the directory name exactly.
2. `name` is unique across all skills and treated as stable after release.
3. `description` states **when** to trigger the skill, not vague marketing text.
4. Keep `SKILL.md` concise and procedural; move long tables or reference manuals into `references/`.
5. Avoid hardcoding user-specific paths, vendor endpoints, or API credentials.
6. Run `python3 -m motion_artist_kit validate` and `pytest` after every change.
