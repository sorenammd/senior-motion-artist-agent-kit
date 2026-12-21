# V2 Three-Axis QA and Scoring Contract

## Principle

A successful render is evidence of technical execution, not evidence of good animation. Report three axes independently and only then calculate the overall result.

## Axis A — Technical Integrity (deterministic)

Verify:
- 120 frames, frames 1–120 inclusive, exactly 5.0 seconds, 24 fps;
- 1920×1080, 16:9, H.264 MP4, expected pixel format, no audio;
- media fully decodes; no missing, duplicate, black, frozen, or corrupt frames;
- all expected final files exist and are non-empty;
- editable `.blend` opens in a fresh Blender process;
- dependencies, textures, linked assets, fonts, and caches resolve;
- render settings and project version are recorded;
- checksums and file sizes are included in the manifest.

## Axis B — Animation Mechanics (deterministic + visual)

Verify over the full timeline and the affected frame intervals:
- planted foot drift is measured relative to character height and support interval;
- center of gravity and counterbalance remain plausible during approach, reach, lift, slip, and catch;
- no IK flips, joint pops, mesh/layer separation, floor penetration, or limb intersections;
- hand reaches the mug handle before grip closure;
- attachment transition preserves mug world transform (no snap);
- mug follows the gripping hand during lift;
- during the slip beat, the mug rotates/translates in a controlled trajectory;
- the second hand makes a visible, stable stabilizing contact;
- grip/catch drift remains within the stated normalized tolerance;
- mug remains inside frame and does not intersect table/character unexpectedly;
- wobble is damped and secondary motion does not destabilize the action.

### Required contact metrics

Do not report a bare value such as `0.69 m` as proof of good hand/prop interaction. Every distance metric must specify:
- what points/anchors were measured;
- which coordinate space was used;
- the frame range;
- the unit;
- the character-height-normalized value;
- the expected tolerance;
- whether lower or higher is better.

For a grip, report handle-to-grip-anchor alignment error and relative hand-to-mug transform drift across the full attachment interval. Normalize linear errors by character height. For a planted foot, normalize drift by character height and report the exact planted interval. If the rig cannot expose the anchors, mark the metric `not_run` and require visual review; do not fabricate a value.

Suggested initial tolerance (must be validated against the actual rig and image scale):
- planted-foot drift: <= 0.01 character heights over a planted interval;
- handle/grip anchor error at closure: <= 0.025 character heights;
- relative grip drift during lift: <= 0.02 character heights;
- catch-hand alignment at stabilization: <= 0.03 character heights.

These are starting thresholds, not universal physical laws. Record the measured scale and justify any deviation before scoring.

## Axis C — Semantic / Artistic Quality (independent visual critique)

Review the complete 5-second clip at normal playback speed, without relying on labels or a contact sheet. Then review the key intervals frame-by-frame.

Ask:
- Can a viewer understand the character approaches a table, notices the mug, grips and lifts it, nearly loses it, catches it with the other hand, and settles?
- Is the intention clear before movement begins?
- Do eyes/head/torso/hand lead in a coherent order where facial controls exist?
- Does the action have anticipation, decisive movement, reaction, and follow-through?
- Is the near-slip event causally legible rather than an arbitrary object twitch?
- Is the second-hand catch visually unmistakable?
- Are the poses readable in silhouette and composition?
- Does the character feel expressive and specific, not like a generic rig translated between points?
- Is each style distinct beyond palette, lighting, or a shader swap?

## Weighted score

Score each dimension from 0 to 5, with evidence and affected frames:

| Dimension | Weight |
|---|---:|
| Story clarity | 15 |
| Acting and intention | 15 |
| Body mechanics and weight | 15 |
| Interaction and contact | 20 |
| Style identity | 15 |
| Timing, spacing, and continuity | 10 |
| Composition and visual hierarchy | 5 |
| Technical integrity | 5 |
| **Total** | **100** |

Calculate `weighted_total_0_to_100 = sum(weight * score / 5)`.

## Status rules

- **PASS:** score >= 82; story clarity >= 4.0/5; each core dimension (acting, mechanics, interaction, style identity) >= 3.5/5; no unresolved critical or major defect; all three axes reviewed; full playback reviewed; independent critic completed; project reopen and media probe passed.
- **PASS_WITH_WARNINGS:** score 70–81.9, no critical defect, and no unresolved major failure in story clarity, mechanics, or interaction. Warnings must be listed.
- **FAIL:** score < 70, or any critical defect, or any unresolved major defect that makes the action unclear or interaction invalid.
- **NOT_RUN:** required evidence or review was not performed. Missing evidence must never be silently converted to PASS.

A style's Technical Integrity axis may pass while its overall result fails. The batch passes only if every requested style has a reported result; a batch can be delivered with failures, but must not be advertised as fully passing.

## Independent critic protocol

The critic should receive the rendered clip, the story brief, style bible, and review rubric, but not the generator's self-score, QA status, or preferred conclusion. The critic must provide:
- dimension scores and evidence;
- critical/major/minor findings;
- exact frame ranges;
- likely cause and minimum repair;
- a concise verdict on story readability and style identity.

If a separate critic agent is unavailable, start a fresh independent review context and hide the generator's self-assessment. Record that limitation.
