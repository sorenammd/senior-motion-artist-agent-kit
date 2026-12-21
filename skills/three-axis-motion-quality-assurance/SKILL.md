---
name: three-axis-motion-quality-assurance
description: Use when evaluating technical integrity, scale-normalized animation mechanics, and semantic/artistic quality as three separate, non-collapsible QA axes.
---

# Three-Axis Motion Quality Assurance

## Goal

Determine whether the clip is technically valid, mechanically coherent, and artistically successful. These are separate questions.

## Axis A — Technical Integrity

Check exact duration, FPS, frame count, resolution, aspect ratio, encoding, decode integrity, missing/black frames, editable-project reopen, dependencies, caches, and reproducibility.

## Axis B — Animation Mechanics

Check rig stability, pose continuity, foot plants, weight transfer, arcs, grip closure, hand/mug transform stability, slip trajectory, second-hand catch, object intersections, and damping. Normalize linear errors by character height and state measurement space/anchors.

## Axis C — Semantic / Artistic Quality

Review full-speed story clarity, acting, intention, anticipation, reaction, readable silhouette, style identity, visual hierarchy, and final pose. The critic must not use text labels as evidence that the story is readable.

## Score and status

Use `references/workflows/three_axis_qa.md`. PASS requires >=82/100, story clarity >=4/5, each core dimension >=3.5/5, no unresolved critical/major defect, complete reviews, successful media probe, and successful project reopen.

## Output

- `qa/qa_report.json`
- `qa/animation_quality_score.json`
- `qa/interaction_metrics.json`
- `qa/critic_report.md`
- QA contact sheets and diagnostic evidence

A successful FFmpeg/Blender command alone does not satisfy QA. Never set unrun or unobserved checks to PASS.
