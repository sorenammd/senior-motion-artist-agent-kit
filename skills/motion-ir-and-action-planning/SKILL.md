---
name: motion-ir-and-action-planning
description: Use when translating an approved shot brief and golden poses into a schema-validated Motion IR JSON and explicit contact/dependency graph.
---

# Motion IR and Action Planning

## Goal
Produce a deterministic plan that separates dramatic intent from low-level rig operations.

## Procedure
1. Read the shot brief, style bible, scene manifest, and rig manifest.
2. Divide the action into named beats with start/end frames and dramatic intent.
3. Assign primary and secondary targets to each beat.
4. Define key pose targets and expected support state.
5. Define motion layers: root, body, head, arms, legs, hands, face, props, secondary, environment, camera, effects.
6. Define contact events and their temporal windows.
7. Decide per element whether motion is keyframed, procedural, simulated, or hybrid.
8. Define dependencies: e.g. hand reach precedes grip; grip precedes prop lift; release precedes free rigid-body motion.
9. Define QA acceptance criteria before authoring.
10. Validate the JSON against `schemas/motion_ir.schema.json`.
11. Check frame arithmetic and ensure all events fit inside the 5-second range.

## Planning rules
- Represent events explicitly; do not hide a multi-step action in one vague prompt.
- Use a small number of meaningful key poses, not arbitrary dense keys.
- Include intentional holds and reaction time.
- Distinguish world motion from character-local motion and draw order.
- Make contact windows explicit.

## Output
`motion_ir.json`, action dependency graph, and planning notes.
