# Senior Motion Artist Agent Kit

A cross-platform, open-source **Agent Skills** developer kit for coordinating animation direction, rigged character acting, prop contact mechanics, independent critique, scoped repair, and three-axis QA across **Google Antigravity**, **OpenAI Codex**, and **Anthropic Claude Code**.

- **Kit version:** `1.0.0` (SemVer — distinct from animation benchmarks V1/V2/V3)
- **Canonical skills:** `18` portable `SKILL.md` directories (single source of truth)
- **Runtime dependencies:** Python `>=3.9` standard library only for the kit CLI
- **License:** [MIT](LICENSE)

## Platform support matrix

Checked against official vendor documentation on **2026-12-21**. See [docs/platform-support.md](docs/platform-support.md) for details, tested versions, and limitations.

| Platform | Support level | Project path | User path | Native manifest |
| --- | --- | --- | --- | --- |
| Google Antigravity (`agy 1.6.1`) | `SUPPORTED_AND_TESTED` | `.agents/skills/` | `~/.gemini/config/skills/` | `adapters/antigravity/plugin.json` |
| Anthropic Claude Code (`claude 2.1.299`) | `SUPPORTED_AND_TESTED` | `.claude/skills/` | `~/.claude/skills/` | `adapters/claude-code/.claude-plugin/plugin.json` |
| OpenAI Codex | `SUPPORTED_DOCUMENTED` | `.agents/skills/` | `~/.codex/skills/` | `adapters/codex/plugin.json` |

> **Honest scope:** Installing skills provides instructions, schemas, and validation helpers only. It does **not** install Blender, FFmpeg/`ffprobe`, API credentials, Gemini access, or model entitlements.

## Quick start (safe dry-run first)

```bash
# Run directly from source (no external dependencies)
export PYTHONPATH=src

# Validate all 18 skills, schemas, samples, adapters, and links
python3 -m motion_artist_kit validate

# Inspect your environment and current installs
python3 -m motion_artist_kit doctor

# Preview an installation without touching disk
python3 -m motion_artist_kit install --platform antigravity --scope project --dry-run

# Install into project or user scope
python3 -m motion_artist_kit install --platform antigravity --scope project
python3 -m motion_artist_kit install --platform claude --scope user
python3 -m motion_artist_kit install --platform codex --scope project

# Update safely (backs up changed files; preserves local user edits unless --force)
python3 -m motion_artist_kit update --platform claude --scope user

# Uninstall conservatively (removes only kit-owned files)
python3 -m motion_artist_kit uninstall --platform antigravity --scope project

# Build source archives + native plugin bundles + SHA256SUMS.txt
python3 -m motion_artist_kit package
```

See [docs/installation.md](docs/installation.md) for manual installation without running the CLI.

## What is inside

- `skills/` — 18 canonical, trigger-focused Agent Skills (`folder == name`)
- `schemas/` — JSON Schemas for Motion IR, QA reports, quality scores, and shot manifests
- `config/` — project defaults and 11 broad visual style profiles
- `references/` — Blender 5.x backend notes, provider/tool contracts, and QA/repair workflows
- `adapters/` — thin platform manifests (no duplicated skill instructions)
- `src/motion_artist_kit/` — zero-dependency CLI for validation, install/update/uninstall, doctor, and packaging
- `examples/` — sample JSON manifests and V1/V2/V3 benchmark summaries

## Key architectural rule: hybrid look-dev vs rigged motion

Based on evidence from the [V2 vs V3 benchmarks](examples/benchmarks/v3-gemini-clean-plate-hybrid/README.md), optional image-generation providers (such as Gemini) excel at visual development and clean-plate environments, while character acting, timing, IK/FK contacts, and critical prop interactions must remain editable and deterministic. See [docs/architecture.md](docs/architecture.md).

## Documentation

- [Architecture & Trust Boundaries](docs/architecture.md)
- [Platform Support Matrix](docs/platform-support.md)
- [Installation & Manual Setup](docs/installation.md)
- [Authoring Skills](docs/authoring-skills.md)
- [Extending Backends & Providers](docs/extending-backends.md)
- [Migration: V2 Kit to Developer Kit 1.0](docs/migration-v2-to-kit-1.0.md)
- [Provenance & Exclusions](docs/provenance.md)
- [Troubleshooting](docs/troubleshooting.md)

## Contributing & Security

- [CONTRIBUTING.md](CONTRIBUTING.md)
- [SECURITY.md](SECURITY.md)
- [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)
- [SUPPORT.md](SUPPORT.md)
- [CHANGELOG.md](CHANGELOG.md)
