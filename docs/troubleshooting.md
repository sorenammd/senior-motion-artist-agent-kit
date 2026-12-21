# Troubleshooting

### `Collision with unowned file` during install
An existing skill or file with the same name is present without a kit ownership manifest. Inspect it before deciding whether to install into an alternate `--target` or pass `--force` (which backs up overwritten files first).

### `Refusing to remove unsafe path` or symlink error
The installer rejects symlinks and path traversals outside the resolved install root as a security safeguard. Replace any symlinked destination with a normal directory or specify `--target`.

### Skills do not appear immediately in my tool
- **Antigravity:** Confirm skills are in `.agents/skills/<name>/SKILL.md` or `~/.gemini/config/skills/<name>/SKILL.md`, and refresh/restart the UI if cached.
- **Claude Code:** Confirm `.claude/skills/<name>/SKILL.md` or `~/.claude/skills/<name>/SKILL.md` exists and start a new session.
- **Codex:** Confirm `.agents/skills/<name>/SKILL.md` or `~/.codex/skills/<name>/SKILL.md` exists.

### `ffprobe failed` when running `scripts/validate_video.py`
Install FFmpeg (which includes `ffprobe`) and ensure it is on `PATH`. Run `python3 -m motion_artist_kit doctor` to verify detected tools.

### User-edited skill skipped on `update` or `uninstall`
By design, the installer preserves modified kit-owned files so local customizations are never silently lost. Run with `--dry-run` to review affected files, or pass `--force` to back up and replace them.
