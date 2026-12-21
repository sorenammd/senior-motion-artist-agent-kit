# Installation Guide

## Requirements

- **Kit CLI:** Python `>=3.9` (standard library only; no `pip` dependencies required).
- **Optional production tools (not bundled):** Blender 5.x, FFmpeg/`ffprobe`, and an optional image-generation provider (such as Gemini).

## Using the CLI from a cloned repo

```bash
git clone https://github.com/sorenammd/senior-motion-artist-agent-kit.git
cd senior-motion-artist-agent-kit
export PYTHONPATH=src

# Verify kit integrity first
python3 -m motion_artist_kit validate
python3 -m motion_artist_kit list

# Preview before installing (recommended)
python3 -m motion_artist_kit install --platform antigravity --scope project --dry-run
```

## Platform commands

### Google Antigravity

```bash
# Project scope (.agents/skills/)
python3 -m motion_artist_kit install --platform antigravity --scope project
# User scope (~/.gemini/config/skills/)
python3 -m motion_artist_kit install --platform antigravity --scope user
# Subset of skills only
python3 -m motion_artist_kit install --platform antigravity --scope project \
  --skills rig-capability-discovery,contact-and-prop-interaction,three-axis-motion-quality-assurance
```

### Anthropic Claude Code

```bash
# Project scope (.claude/skills/)
python3 -m motion_artist_kit install --platform claude --scope project
# User scope (~/.claude/skills/)
python3 -m motion_artist_kit install --platform claude --scope user
```

### OpenAI Codex

```bash
# Project scope (.agents/skills/)
python3 -m motion_artist_kit install --platform codex --scope project
# User scope (~/.codex/skills/)
python3 -m motion_artist_kit install --platform codex --scope user
```

## Update, doctor, and uninstall

```bash
python3 -m motion_artist_kit doctor --platform claude
python3 -m motion_artist_kit update --platform claude --scope user
python3 -m motion_artist_kit uninstall --platform claude --scope user --dry-run
python3 -m motion_artist_kit uninstall --platform claude --scope user
```

### Safety guarantees

- Unowned colliding files are never overwritten without `--force`.
- Kit-owned files edited by the user are preserved during `update` and `uninstall` unless `--force` is passed.
- Backups are written to `.motion-artist-kit-backups/<timestamp>/` before replacing kit-owned files.
- Symlinks and path traversals outside the install root are rejected.
- Shared parent directories (`.agents/skills/`, `~/.claude/skills/`, etc.) are never removed.

## Manual installation (no CLI)

Copy any folder(s) from `skills/<skill-name>/` directly into:

- **Antigravity:** `<project>/.agents/skills/` or `~/.gemini/config/skills/`
- **Claude Code:** `<project>/.claude/skills/` or `~/.claude/skills/`
- **Codex:** `<project>/.agents/skills/` or `~/.codex/skills/`

Do **not** rename skill folders; keep each folder name identical to the YAML `name:` field inside its `SKILL.md`.
