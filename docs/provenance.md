# Provenance and Excluded Material

## Authorship and license

Original code, developer tooling, adapters, documentation, schemas, and normalized skill workflows are released under the [MIT License](../LICENSE), copyright 2026 mohammad mohammadi (`sorenammd`).

## Baseline source preservation

This release was refactored from `senior-motion-artist-agent-kit-v2.zip` (`77,953` bytes, SHA-256 `de8a50dcd6a6a501ad10db96f51197cb0e0159b770b3e91573fd50d235043dfc`, 44 files verified byte-for-byte against the extracted baseline).

## Explicitly excluded files

| Item | Reason |
| --- | --- |
| `REFERENCES/blender_5x_rig_standard_adaptation.md` (and any full external `Blender 5.x 2D Rigging Standard.md`) | Redistribution rights of the external source document could not be verified. Replaced with an independently authored generic guide (`references/blender_5x_backend_notes.md`). |
| `PROMPTS/START_V2_REGENERATION_PROMPT.md` | Contained local private filesystem paths (`/home/...`). Summarized cleanly in `examples/benchmarks/v2-mug-interaction/README.md`. |
| V1/V2/V3 rendered `.mp4` videos, `.blend` projects, raw PNG frames, and generated image references | Large run-specific production outputs and third-party-generated image assets excluded from the lightweight developer kit. |
| Credentials, `.env` files, API keys, local tool state | Never committed or published. |
