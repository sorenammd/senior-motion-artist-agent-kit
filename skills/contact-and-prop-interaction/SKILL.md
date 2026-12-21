---
name: contact-and-prop-interaction
description: Use when building or debugging grounded foot plants, prop grips, lifts, slips, catches, releases, and explicit attachment offsets without drift or snapping.
---

# Contact and Prop Interaction

## Goal

Make every physical relationship explicit, continuous, and measurable.

## V2 mug interaction sequence

1. Identify table, mug, handle, primary hand grip anchor, and second-hand stabilization anchor.
2. Define approach separately from contact.
3. Align the primary hand to the handle before grip closure.
4. Calibrate the attachment offset at grip time so the mug does not jump.
5. Preserve the relative hand-to-mug transform through the lift.
6. Define the slip as a controlled, authored event with a readable trajectory and clear trigger.
7. Move the second hand toward the mug and establish a visible stabilizing contact.
8. Transfer or share constraint ownership without a transform pop.
9. Dampen the mug wobble and preserve a stable final hold.

## Contact graph

Every contact record must include source anchor, target anchor, contact type, start/end frames, tolerance, coordinate space, transition behavior, and evidence method. Use `ground_lock`, `hard_attach`, `soft_contact`, or `collision_only` as appropriate.

## Measurement rules

- Never use an unlabeled distance as proof of contact quality.
- Report normalized linear error as a fraction of character height in addition to raw units.
- For attached intervals, measure relative transform drift, not only a single-frame distance.
- Separate alignment error at closure from drift during attachment.
- If the rig lacks anchors, state that the metric is not run and perform explicit visual review.

## Failure cases

Mug snap at grip, mug not following hand, grip drifting, unexplained slip, second hand hovering without contact, object/body/table penetration, or a final hold that is not secure.
