---
name: rig-capability-discovery
description: Use before animating any character rig to inspect actual controls, IK/FK chains, anchors, facial rigs, and safe ranges, producing a machine-readable rig manifest.
---

# Rig Capability Discovery

## Goal
Give the agent a truthful, structured description of what the rig can and cannot do.

## Procedure
1. Inspect the project/armature and extract object names, bone names, parent relationships, collections, constraints, drivers, shape keys, drawing substitutions, and custom properties.
2. Classify controls as animator-facing control, mechanism, or deform control when possible.
3. Discover IK chains, pole targets, FK controls, root, head/neck pivots, hands, feet, facial controls, gaze targets, props, anchors, and draw-order controls.
4. Record joint limits, scale inheritance, constraints, local axis conventions, local depth conventions, and unsupported directions.
5. Inspect whether hand poses are a library, finger rig, split palm/finger layers, or static drawings.
6. Inspect foot system: heel, ball, toe, planted foot, ground plane, and reverse-foot or equivalent.
7. Test a conservative range of motion and render representative diagnostic frames.
8. Flag controls that snap, flip, shear, expose seams, lose alpha order, or fail under root motion.
9. Build `rig_manifest.json` with control names and verified capabilities.
10. Do not animate through a guessed bone name. Re-discover or request clarification if a target is missing.

## Blender 5.x compatibility
Probe exact Blender version and API properties before scripting. Verify Action slots, NLA action-slot binding, Bone Collections, PoseBone APIs, EEVEE engine identifiers, and compositor behavior on the actual build.

## Output
`rig_manifest.json`, `rig_readiness_report.md`, and a diagnostic contact sheet.
