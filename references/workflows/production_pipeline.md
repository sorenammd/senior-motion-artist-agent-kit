# Production Pipeline: One Five-Second Shot per Style

## 0. Run setup

- Resolve `RUN_MODE`, selected style IDs, frame rate, resolution, and output path.
- Enforce `duration_seconds = 5.0`.
- For the default 24 fps configuration, enforce frame 1 through 120 inclusive and 120 output frames.
- Create one isolated work folder per style. Never share mutable per-style scene files unless the engine supports explicit linked assets and versioned overrides.

## 1. Scene and rig discovery

- Inventory all source assets, rigs, control bones, deform bones, constraints, drawing substitutions, materials, props, anchors, stage layers, and camera settings.
- Build a `rig_manifest.json` describing the controls the agent may use.
- Build a `scene_manifest.json` describing world coordinates, depth conventions, environment layers, props, collision proxies, and camera.
- Test whether the editable project opens and whether the rig evaluates at the default pose.
- Mark missing controls and uncertain asset semantics. Do not guess.

## 2. Visual development with Gemini

For each style, generate:

1. Character model reference (front and three-quarter views; side view when useful).
2. Environment reference.
3. Prop reference.
4. Storyboard/key-pose contact sheet.
5. Isolated asset references only when required.

Keep one style bible and use the same character reference as the identity anchor for all subsequent images. Review images before extracting assets. Regenerate images that have inconsistent anatomy, unreadable silhouettes, malformed hands, missing overlap regions, or contradictory perspective.

## 3. Asset preparation

- Identify what must remain separate for animation.
- Preserve sufficient hidden overlap for joints and occlusion.
- Separate hands from cuffs, front/back hand layers for grasping, facial features, hair groups, clothing, and props when required by the rig.
- Keep a stable pivot/origin convention.
- Record each asset's parent control, local depth, visibility, and interaction anchors.
- Avoid treating a sample layer count or sample dimensions as universal.

## 4. Rig discovery and readiness

- Parse the rig hierarchy and control metadata.
- Prefer artist-facing controls over raw deform bones.
- Verify IK/FK, pole targets, foot controls, hand controls, face controls, drawing swaps, and prop sockets.
- Check joint limits and known rig defects.
- Run a short range-of-motion diagnostic before animation if the rig is new or untrusted.
- If the rig is not animation-ready, produce a blocker report and a minimal rig repair plan.

## 5. Directing and storyboard

- Translate the brief into dramatic beats.
- Define the character's intention and emotional transition.
- Define entrance/exit, screen direction, camera composition, contact points, and prop trajectory.
- Create golden poses at the major story beats.
- Evaluate line of action, silhouette, balance, gaze, negative space, and stage readability.
- Do not densely animate before golden poses are approved.

## 6. Motion planning

- Generate a Motion IR file.
- Define timing and frame ranges for each beat.
- Define targets and supported contact states.
- Identify which motion is keyframed, procedural, simulated, or hybrid.
- Define motion layers (root/body/face/arms/legs/props/secondary/environment/camera/effects).
- Define acceptance tests before implementation.

## 7. Blocking

- Author only the minimum key poses needed to communicate the action.
- Review at actual playback speed.
- Make sure the action reads inside five seconds.
- Use stepped or held blocking where appropriate; do not smooth too early.
- Validate root movement, support foot, contact timing, and stage placement.

## 8. Refinement

- Add breakdown poses and motion arcs.
- Refine timing and spacing.
- Refine head/eye lead and body follow.
- Coordinate shoulder/elbow/wrist and hip/knee/ankle chains.
- Use IK for stable contacts and FK for expressive arcs where appropriate.
- Ensure motion curves do not produce unintended overshoot or pops.
- Refine line of action, silhouette, and negative space.

## 9. Interactions and physics

- Build a contact graph for hands, feet, props, and surfaces.
- Define attach, carry, release, and collision states.
- Use constraint switching with calibrated offsets so objects do not jump during attachment changes.
- Use proxy colliders rather than relying on detailed art meshes where possible.
- Add spring/pendulum motion for simple secondary motion.
- Use cloth/soft-body/rigid-body simulation only when the visual result benefits from it.
- Blend simulation influence artistically and bake the result before final render.

## 10. Stage and camera

- Separate character-local layer order from world-space depth.
- Validate foreground/background occlusion.
- Keep camera framing stable and preserve character proportions.
- Use orthographic projection for flat 2D cutout scenes unless perspective is intentionally required.
- Add parallax and environment movement sparingly.
- Keep all environmental motion subordinate to the acting.

## 11. Critique and repair

- Render preview frames at representative poses and render a low-cost full preview.
- Inspect the full sequence at target speed.
- Have the Motion Critic review temporal performance independently.
- Run deterministic checks for contacts, joint integrity, motion continuity, depth order, simulation cache, and render consistency.
- Repair the smallest failing region.
- Re-run only dependent checks and then re-run the full-shot acceptance suite.
- Stop after the configured repair limit and report unresolved issues honestly.

## 12. Bake and render

- Bake physics and procedural results that must remain deterministic.
- Verify the final render range and exact frame count.
- Render the master frames and encode the final video.
- Probe the encoded media to confirm exact duration, frame rate, frame count, resolution, and audio state.
- Reopen the editable project and verify it evaluates correctly.

## 13. Delivery

Deliver the MP4, editable project, Motion IR, style bible, Gemini references, storyboard, preview, contact sheet, QA report, and manifest for every style. Create a top-level comparison contact sheet and report.
