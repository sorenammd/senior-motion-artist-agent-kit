# Security Policy

## Reporting a vulnerability

If you discover a security issue (e.g., path traversal, symlink escape, unintended deletion, or secret exposure), **do not** open a public issue containing exploit details or secrets.

Use GitHub's **Private vulnerability reporting** ("Security" tab → "Report a vulnerability") on this repository, or open a minimal placeholder issue asking `@sorenammd` for a private contact channel without posting sensitive details.

## Security design

- Zero third-party runtime dependencies in `motion_artist_kit`.
- No telemetry, tracking, background daemons, auto-updaters, or network calls during install/update/uninstall.
- Strict path-containment and symlink checks on every file write and removal.
- Explicit `--force` required before overwriting unowned files or user-modified kit files.
