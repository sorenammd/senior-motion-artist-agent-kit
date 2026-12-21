# Extending Backends and Providers

The kit defines **capability contracts** rather than hard-coding a single vendor or engine (see [references/tool_contracts.md](../references/tool_contracts.md)).

## Animation backends

Blender 5.x is the verified reference backend (see [references/blender_5x_backend_notes.md](../references/blender_5x_backend_notes.md)). To add a new backend (e.g., Godot, Spine, Rive, Maya, or a custom 2D engine), implement and document:

1. **Inspection:** enumerate scene objects, rigs, controls, rest axes, frame range, and engine version.
2. **Authoring:** write editable keyframes/curves/constraints (prefer control rigs over raw deform bones).
3. **Contact evaluation:** compute evaluated world positions for anchors normalized by character height (`ch`).
4. **Reopen verification:** save and reopen the editable project in a fresh headless process.
5. **Rendering:** emit deterministic frame sequences suitable for `scripts/validate_video.py`.

## Image-generation providers

Gemini is an **optional** visual-development provider. Any alternative provider must:

- record exact model/provider ID, full prompt, aspect ratio, and output file hash;
- stop retrying on quota/429 failures and report exact status truthfully;
- never represent generated still images as rigged animation or editable scenes;
- support seamless clean-plate workflows when combined with rigged character motion.

## Style profiles

Add new visual styles in `config/style_catalog.yaml` with distinct definitions across silhouette, construction, edge/line, material/texture, palette/lighting, motion cadence, and secondary motion/camera grammar.
