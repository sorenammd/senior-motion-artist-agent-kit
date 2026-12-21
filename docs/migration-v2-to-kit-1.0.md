# Migration Map: V2 Kit to Developer Kit 1.0.0

| V2 Source Path | Kit 1.0.0 Path | Notes |
| --- | --- | --- |
| `skills/00-orchestrator/SKILL.md` .. `skills/17-interaction-stress-test/SKILL.md` | `skills/<frontmatter-name>/SKILL.md` | Normalized all 18 folder names to match YAML `name:` identically; sharpened trigger descriptions; kept names stable. |
| `SCHEMAS/*.schema.json` | `schemas/*.schema.json` | Preserved verbatim. |
| `CONFIG/*.yaml` | `config/*.yaml` | Lowercase directory; updated internal references. |
| `WORKFLOWS/*.md` | `references/workflows/*.md` | Moved under `references/` with updated links. |
| `TOOLS/tool_contracts.md` | `references/tool_contracts.md` | Moved under `references/`. |
| `TOOLS/validate_video.py` | `src/motion_artist_kit/video_validator.py` + `scripts/validate_video.py` | Packaged cleanly into CLI module with thin wrapper. |
| `EXAMPLES/sample_*.json` | `examples/samples/*.json` | Validated by pure-stdlib schema checker. |
| `REFERENCES/blender_5x_rig_standard_adaptation.md` | *(excluded; replaced by independently authored `references/blender_5x_backend_notes.md`)* | Avoided citing/reproducing details from an external private source document. |
| `PROMPTS/MASTER_MULTI_STYLE_VIDEO_PROMPT_V1.md` | `examples/benchmarks/v1-paper-bird/README.md` | Summarized as historical benchmark. |
| `PROMPTS/START_V2_REGENERATION_PROMPT.md` | `examples/benchmarks/v2-mug-interaction/README.md` | Excluded raw file (contained local `/home/...` workspace paths); summarized benchmark contract & evidence. |
| `TASKS/*`, `SKILL_INDEX.md`, `AGENT_INSTRUCTIONS.md`, `VERSION.md` | Replaced by `README.md`, `docs/*`, `VERSION`, `CHANGELOG.md` | Consolidated without duplicating instructions. |
