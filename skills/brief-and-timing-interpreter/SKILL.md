---
name: brief-and-timing-interpreter
description: Use when converting a user animation request into a constrained shot brief, exact frame-range beat map, aspect ratio, duration contract, and acceptance checklist.
---

# Brief and Timing Interpreter

## Goal
Convert natural-language requests into a precise production brief without losing the user's creative intent.

## Procedure
1. Extract subject, action, emotion, setting, visual style, camera intent, output format, duration, aspect ratio, FPS, and audio requirements.
2. Separate mandatory requirements from preferences.
3. If the user gives no story, use the V2 mug grip/lift/slip/catch interaction benchmark in the master prompt.
4. Lock duration to exactly 5.0 seconds. Default to 24 fps and frames 1–120 inclusive.
5. Divide the shot into readable dramatic beats. Each beat must have a purpose, start/end frame, pose target, and visible state change.
6. Check that the action is feasible in five seconds. Reduce unnecessary actions rather than compressing every motion unnaturally.
7. Define screen direction, entry/exit, camera size, subject placement, and negative-space requirements.
8. Define whether the shot is continuous or contains cuts. Default to one continuous shot for style comparison.
9. Write the shot brief to `shot_brief.md` and timing to Motion IR.

## Quality gate
- The action is understandable without explanation.
- The beats fit the frame budget.
- The duration/frame arithmetic is consistent.
- The camera plan does not hide the main action.
- No mandatory requirement is silently ignored.
