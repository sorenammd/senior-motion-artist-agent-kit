# Changelog

All notable changes to the **Senior Motion Artist Agent Kit** developer package are recorded here. Kit SemVer (`1.0.0`) is distinct from the V1/V2/V3 animation benchmark labels.

## [1.0.0] - 2026-12-21

### Added
- Canonical single-source-of-truth layout for all 18 portable Agent Skills (`skills/<name>/SKILL.md` matching YAML frontmatter `name:`).
- Cross-platform native adapter manifests for Google Antigravity, Anthropic Claude Code, and OpenAI Codex (no duplicated skill bodies).
- Zero-dependency Python CLI (`motion_artist_kit`) supporting `validate`, `list`, `install`, `update`, `uninstall`, `doctor`, and `package`.
- Ownership manifest, `--dry-run`, collision safety, backup-on-update, user-edit preservation, symlink/traversal guards, and conservative uninstall.
- Pure-stdlib YAML frontmatter validator, relative-link checker, and JSON Schema Draft subset validator.
- Reproducible release packager emitting source `.tar.gz`/`.zip`, native plugin ZIPs, and `SHA256SUMS.txt`.
- Full test suite, GitHub Actions CI, MIT license, and community governance files.
- Benchmark summaries for V1 (paper bird), V2 (ceramic mug stress test), and V3 (Gemini clean-plate hybrid).

### Changed
- Replaced `REFERENCES/blender_5x_rig_standard_adaptation.md` with independently authored `references/blender_5x_backend_notes.md`.
- Excluded local workspace paths and heavy production outputs from distribution.
- Sharpened skill descriptions to focus on concrete trigger conditions.
