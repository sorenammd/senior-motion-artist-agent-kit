---
name: scoped-motion-repair
description: Use when repairing a verified defect from critique or QA while keeping edits strictly scoped to the failing frames, controls, or camera parameters.
---

# Scoped Motion Repair

## Goal
Fix the reported defect with the smallest possible change and avoid regressions.

## Procedure
1. Read the issue report and identify affected frames, controls, assets, constraints, and dependent caches.
2. Classify the root cause: design, timing, curve, rig, contact, depth, dynamics, stage, or render.
3. Snapshot or branch the current approved project revision.
4. Edit only the affected control set and frame range where possible.
5. Preserve unrelated approved keyframes and motion layers.
6. Re-render affected frames and inspect them.
7. Run the issue-specific verifier.
8. If the change affects root motion, timing, contact, or simulation, review the full shot and invalidate/rebake dependent caches.
9. Update Motion IR, revision history, and repair notes.
10. Stop after the configured repair limit and report unresolved defects.

## Guardrails
- Never delete an approved action to fix a local error.
- Never change the story or golden pose without a review gate.
- Never hide a failing QA result.
- Never call a visual approximation a physical solution.

## Output
Repair diff, revised preview, updated QA, and changelog.
