# OpenAI Codex Adapter

- **Support level:** `SUPPORTED_DOCUMENTED` (Codex CLI was not installed in the release host; filesystem installation is fixture-tested)
- **Project skills path:** `.agents/skills/<skill-name>/SKILL.md`
- **User skills path:** `~/.codex/skills/<skill-name>/SKILL.md`
- **Portable Agent Plugins manifest:** `plugin.json` (with `extensions["com.openai"]` metadata per OpenAI developer documentation)

Install skills with:

```bash
python3 -m motion_artist_kit install --platform codex --scope project
python3 -m motion_artist_kit install --platform codex --scope user
```
