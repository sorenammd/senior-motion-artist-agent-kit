---
name: visual-style-director
description: Use when defining or auditing a seven-dimension visual and motion style bible so each style differs in construction and movement rather than only color or shader presets.
---

# Visual Style Director

## Goal
Create an original style bible and prevent style drift between images, assets, and frames.

## Procedure
1. Load the selected style profile from `config/style_catalog.yaml`.
2. Expand it into a one-page style bible with palette, shape language, proportions, line/material treatment, shading, texture, environment construction, animation cadence, motion exaggeration, camera language, and compositing rules.
3. Define character identity invariants: silhouette, head/body ratio, face construction, costume, distinctive details, and prop relationships.
4. Define animation invariants: cadence, hold length, anticipation, spacing, smear policy, secondary-motion amplitude, and acceptable imperfections.
5. Define environment invariants: depth, parallax, texture scale, lighting, prop design, and background activity.
6. Write positive and negative visual constraints for Gemini prompts.
7. Re-check all generated references and rendered keyframes against the bible.
8. Update the bible only through versioned decisions; do not silently redefine a style halfway through a shot.

## Rules
- Use broad categories, not exact imitation of named works or living artists.
- A style is more than a color filter. It includes design, motion grammar, exposure/cadence, staging, texture, and rendering.
- Preserve the same action beats across style variants while allowing style-specific timing and exaggeration.

## Output
`style_bible.md` with version, rules, references, and drift checklist.
