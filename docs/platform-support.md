# Platform Support Matrix

Official documentation checked on **2026-12-21**. Support labels follow strict evidence rules:

- `SUPPORTED_AND_TESTED`: installer/adapter smoke-tested AND native manifest validated with the real vendor CLI on the stated version.
- `SUPPORTED_DOCUMENTED`: official format implemented and filesystem installer fixture-tested, but vendor CLI was unavailable for live validation on the release host.
- `EXPERIMENTAL`: incomplete or dependent on unstable/preview APIs.
- `NOT_SUPPORTED`: explicitly unsupported.

| Platform & Surface | Official Discovery (Project) | Official Discovery (User) | Native Plugin Manifest | Support Level | Tested Version / OS / Date |
| --- | --- | --- | --- | --- | --- |
| **Google Antigravity** (App / IDE / CLI) | `.agents/skills/<name>/SKILL.md` | `~/.gemini/config/skills/<name>/SKILL.md` *(also scans `~/.agents/skills/`)* | `plugin.json` (JSON/JSONC, documented fields only) | `SUPPORTED_AND_TESTED` | `agy 1.6.1`, Linux, 2026-12-21 |
| **Anthropic Claude Code** | `.claude/skills/<name>/SKILL.md` | `~/.claude/skills/<name>/SKILL.md` | `.claude-plugin/plugin.json` (`skills: "./skills"`) | `SUPPORTED_AND_TESTED` | `claude 2.1.299`, Linux, 2026-12-21 |
| **OpenAI Codex** (CLI / App / IDE) | `.agents/skills/<name>/SKILL.md` | `~/.codex/skills/<name>/SKILL.md` | `plugin.json` (portable Agent Plugins with `extensions["com.openai"]`) | `SUPPORTED_DOCUMENTED` | Not installed on release host; fixture-tested on Linux, 2026-12-21 |

## Official references checked

- Antigravity customization discovery & skills: https://antigravity.google/docs/customization-discovery/ and https://antigravity.google/docs/skills/
- OpenAI Codex skills & plugin packaging: https://developers.openai.com/plugins/build/skills, https://developers.openai.com/plugins/concepts/plugins, and https://developers.openai.com/plugins/deploy/submission
- Anthropic Claude Code skills & plugins: https://code.claude.com/docs/en/skills, https://code.claude.com/docs/en/plugins, and https://code.claude.com/docs/en/plugins-reference

## Known limitations & manual steps

- **Shared `.agents/skills/` directory:** Both Antigravity and Codex scan project-local `.agents/skills/`. Running `install --scope project` once for either platform makes the skills discoverable to both. Use `--target` if you want separate directories.
- **No silent MCP/hook/env changes:** This kit ships zero MCP servers, hooks, or shell modifications. Users configure Blender, FFmpeg, or image-generation providers separately.
- **Codex CLI validation:** Because `codex` was not installed on the build machine, Codex support is honestly labeled `SUPPORTED_DOCUMENTED`. Contributions confirming live `codex` plugin loading are welcome.
- **Plugin marketplace publication:** Native plugin bundles are built locally and attached to GitHub Releases; submitting to third-party marketplaces requires separate maintainer verification outside this repo.
