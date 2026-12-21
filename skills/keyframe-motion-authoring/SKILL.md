---
name: keyframe-motion-authoring
description: Use when authoring editable blocking, key poses, breakdowns, arcs, interpolation curves, stepped cadences, and layered actions on an inspected rig.
---

# Keyframe Motion Authoring

## Goal
Translate Motion IR into clean editable animation on the existing rig.

## Procedure
1. Confirm the rig manifest and approved golden poses.
2. Create a blocking action with only essential key poses.
3. Set root trajectory, support feet, main body rotations, and large limb targets.
4. Use IK for stable end-effector contacts and FK for expressive arcs where appropriate.
5. Add breakdown poses to define arcs, spacing, and body overlap.
6. Refine curves and interpolation; inspect velocity and acceleration changes.
7. Add head, gaze, hands, facial expression, and gesture timing.
8. Separate animation into named layers/actions when the backend supports it.
9. Avoid accidental double transforms from overlapping clips or constraints.
10. Preserve approved motion ranges and keyframe provenance.
11. Render full preview and critical-frame contact sheets.

## Editing rules
- Do not generate dense per-frame keys unless the style requires frame-by-frame animation.
- Avoid constant linear motion for organic acting unless intentional.
- Use constant interpolation for discrete state changes such as a layer swap or a switch event.
- Use smooth/Bezier transitions for continuous motion, but inspect overshoot.
- Do not let a procedural solver overwrite an approved key pose.

## Output
Editable actions/clips, curve data, preview playblast, and updated Motion IR.
