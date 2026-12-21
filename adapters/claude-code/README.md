# Anthropic Claude Code Adapter

- **Support level:** `SUPPORTED_AND_TESTED`
- **Project skills path:** `.claude/skills/<skill-name>/SKILL.md`
- **User skills path:** `~/.claude/skills/<skill-name>/SKILL.md`
- **Native plugin manifest:** `.claude-plugin/plugin.json` (validated via `claude plugin validate`)

Build and validate the complete plugin bundle (manifest + canonical `skills/`) via:

```bash
python3 -m motion_artist_kit package
claude plugin validate dist/plugins/claude
```
