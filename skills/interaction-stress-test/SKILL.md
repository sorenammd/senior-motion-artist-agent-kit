---
name: interaction-stress-test
description: Use when running or auditing an interaction-heavy grip, lift, slip, two-hand catch, and recovery benchmark with explicit normalized contact metrics.
---

# Interaction Stress Test

## Goal

Prove that the character and prop form a readable, stable interaction. The system must not pass merely because the mug appears near the hand.

## Required phases

1. **Approach:** character reaches the table with weight transfer and stable support.
2. **Notice:** eye/head/torso react to the mug before the hand moves.
3. **Reach:** hand follows a deliberate arc and aligns to the mug handle.
4. **Grip:** fingers/hand close around or visibly secure the handle; attachment begins without a transform snap.
5. **Lift:** mug follows the hand; relative transform stays stable; arm/wrist/torso counterbalance.
6. **Slip:** a controlled tilt/translation communicates temporary loss of control. The cause must be visually plausible.
7. **Catch:** second hand visibly contacts the mug and establishes a stabilizing relationship.
8. **Recover:** mug wobble damps; character registers the near-drop and settles.

## Measurements

Record the exact anchors, coordinate space, frames, units, character height, normalized errors, tolerances, and calculation method for:
- handle-to-primary-grip alignment at closure;
- hand-to-mug relative transform drift during lift;
- mug trajectory and maximum tilt during slip;
- second-hand-to-mug alignment at catch;
- relative transform drift during stabilization;
- mug/table and mug/body clearances during movement.

A bare world-space distance without context is not a valid metric. If anchors are unavailable, mark the metric `not_run` and require visual review.

## Visual requirements

- The mug is visible before contact.
- The first hand visibly grips the handle.
- The mug leaves the table only after grip is established.
- The slip beat is clearly distinct from the normal lift.
- The second hand catches/stabilizes the mug, not merely hovers nearby.
- The final hold shows that the mug is secure.
- No frame label or text is needed to understand the action.

## Failure conditions

Fail this skill if the mug teleports, passes through the hand/table/body, remains detached during lift, falls outside the frame, or the second-hand catch is not visually legible.

## Output

`qa/interaction_metrics.json` plus a concise evidence-based section in `qa/critic_report.md`.
