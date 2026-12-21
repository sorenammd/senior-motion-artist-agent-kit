# Architecture

## Core design: single canonical source of truth

The kit separates portable animation knowledge from platform packaging so skill instructions never drift across tools:

1. **Core skills (`skills/`):** 18 portable Agent Skills following the open `SKILL.md` convention. Directory names match YAML `name:` fields exactly.
2. **Shared resources (`schemas/`, `config/`, `references/`):** JSON Schemas, style catalog, project defaults, workflows, tool contracts, and Blender 5.x compatibility notes.
3. **Platform adapters (`adapters/`):** Thin native plugin manifests (`plugin.json` / `.claude-plugin/plugin.json`) and discovery metadata only. Adapters never duplicate `SKILL.md` files; `motion_artist_kit package` assembles complete plugin bundles into `dist/plugins/<platform>/`.
4. **Developer tooling (`src/motion_artist_kit/`):** Zero-dependency Python CLI covering validation, diagnostics, safe install/update/uninstall with ownership manifests, and reproducible packaging.
5. **Examples & benchmarks (`examples/`):** Sample JSON manifests and historical benchmark notes (V1 paper bird, V2 ceramic mug stress test, V3 Gemini clean-plate hybrid).

## Hybrid production boundary (V2 procedural vs V3 clean-plate hybrid)

Evidence from the V2-vs-V3 matched-beat comparison (`V2 (Procedural Room) vs V3 (Gemini Clean-Plate Hybrid) — Matched Story Beats`) established a clear boundary:

- **What generated images can do well:** Explore original visual styles, produce character/prop model sheets for human or artist review, and supply rich environment clean plates (without target interactive props) that elevate atmosphere and surface craft.
- **What generated images must not replace:** Editable character rigs, deterministic keyframe curves, analytical IK/FK contacts, foot locking, mug grip/slip/catch trajectories, camera continuity, and timing.

### Rules enforced by this kit

1. Keep character motion, rig controls, and contact graphs editable and deterministic.
2. Keep image-generation providers (such as Gemini) **optional**; core skills must execute without them.
3. Record exact provider status and provenance for every generated reference (never mislabel procedural renders or manual assets as AI-generated, and stop retrying on quota errors).
4. Validate environment-to-prop alignment (e.g., table top plane, floor rug contact, layer occlusion) whenever clean plates are used behind rigged characters.
5. Keep technical integrity, animation mechanics, and semantic/artistic quality as **three separate QA axes**.

## Non-goals

- Installing or bundling Blender, FFmpeg, image-generation SDKs, or API credentials.
- Shipping raw `.blend` projects, heavy video renders, or generated image datasets inside the kit.
- Claiming live GUI playback review when only headless frame strips or probes were inspected.
- Modifying shell startup files, global MCP configs, or unrelated user skills during installation.
