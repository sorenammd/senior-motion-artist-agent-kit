# Google Antigravity Adapter

- **Support level:** `SUPPORTED_AND_TESTED`
- **Project skills path:** `.agents/skills/<skill-name>/SKILL.md`
- **User skills path:** `~/.gemini/config/skills/<skill-name>/SKILL.md` (cross-tool `~/.agents/skills/` is also scanned by Antigravity)
- **Native plugin manifest:** `plugin.json` (strictly documented top-level fields only; validated via `agy plugin validate --strict`)

Build the complete plugin bundle (manifest + canonical `skills/`) via:

```bash
python3 -m motion_artist_kit package
agy plugin validate --strict dist/plugins/antigravity
```
