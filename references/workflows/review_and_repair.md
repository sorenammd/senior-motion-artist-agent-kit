# V2 Review and Repair Loop

## Required review order

1. **Story-only review:** watch the complete clip at normal speed without frame labels. Write what happened. If the summary does not match the required mug interaction, story clarity fails.
2. **Acting review:** inspect intention, eye-line, anticipation, decision, effort, alarm, recovery, relief, and final hold.
3. **Mechanics review:** inspect weight, support, foot plants, arcs, joint limits, hand/handle grip, mug transform, second-hand catch, and damping.
4. **Style review:** compare the clip against its style bible and all other styles at matched story beats.
5. **Technical review:** run deterministic checks and reopen the editable project.
6. **Independent score:** critic scores without seeing the generator's score/status.
7. **Repair:** fix the highest-severity defect with the smallest scoped edit; rerender and re-review.

## Review dimensions

### Acting / story
- Is the goal clear before the action?
- Is the mug clearly noticed before the reach?
- Does gaze/head/torso/arm sequence support the intent?
- Is anticipation distinct from the action itself?
- Does the character visibly register the mug slipping?
- Is the second-hand catch unmistakable?
- Does the final relief/settle feel intentional?

### Body mechanics
- Is weight transferred during approach and stop?
- Does the torso counterbalance the reach and lift?
- Are stance feet stable during planted intervals?
- Do shoulder, elbow, wrist, fingers, and torso coordinate?
- Are arcs and spacing intentional?
- Are poses distinct and readable in silhouette?

### Contact and object behavior
- Does the hand align to the handle before closing?
- Does the mug remain stable while gripped and lifted?
- Does the slip have a readable cause and trajectory?
- Does the second hand make real visual contact and stabilize the mug?
- Does the mug preserve world transform across attachment changes?
- Is wobble damped rather than procedurally noisy?

### Style / stage
- Is the style recognizable without a caption?
- Does motion cadence match the style bible?
- Are the character and prop on-model?
- Is the mug and both hands readable in the camera composition?
- Does environment movement support rather than distract?

## Repair protocol

1. Record each issue with severity, category, evidence, exact frame interval, controls/assets, and minimum correction.
2. Fix story/blocking before polish; fix contact before secondary motion; fix style identity before final render.
3. Preserve all approved content outside the repair scope.
4. Render the repaired interval and inspect it.
5. Run relevant deterministic metrics.
6. Re-review full playback when the edit affects timing, balance, object trajectory, grip, or camera.
7. Update Motion IR, critic report, scorecard, and revision history.
8. Stop after four coherent iterations unless the user authorizes more. Report remaining failures honestly.

## Severity

- **Critical:** output cannot open/decode, editable scene corrupt, duration wrong, or interaction fundamentally impossible/unreadable.
- **Major:** story unclear, failed grip/catch, severe foot slide, object teleport, major pose pop, style identity collapse, or large frame crop.
- **Minor:** small seam, mild timing issue, restrained secondary motion mismatch, or slight composition imbalance.
- **Info:** optional artistic improvement that does not block acceptance.
