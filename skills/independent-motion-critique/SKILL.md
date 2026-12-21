---
name: independent-motion-critique
description: Use when performing a blind, independent artistic and mechanics review of rendered frames or previews without seeing the generator self-score.
---

# Independent Motion Critique

## Goal

Find what is wrong, not defend what the generator made. Do not receive the generator's score or claimed status before completing the review.

## Protocol

1. Watch the entire five-second clip at normal speed with no beat labels.
2. Write a one- or two-sentence description of what happened. Compare it to the intended mug interaction.
3. Watch again and inspect key intervals frame-by-frame.
4. Review pose silhouettes, eye-line, anticipation, weight, arcs, contact transitions, slip cause, second-hand catch, and final settle.
5. Compare the clip with its own style bible and the other 10 matched-beat clips.
6. Record every issue with exact frames, severity, evidence, likely cause, and minimum repair.
7. Score each quality dimension from 0 to 5 using the V2 QA rubric.

## Scoring dimensions

Story clarity; acting and intent; body mechanics and weight; interaction and contact; style identity; timing/spacing/continuity; composition/visual hierarchy; technical integrity.

## Style identity check

Identify at least five of the seven signature dimensions demonstrated in the output. At least two must concern construction or motion behavior, not only palette/material.

## Output

`qa/critic_report.md` and `qa/animation_quality_score.json`. The critic must not edit the project; repair belongs to the Repair Artist.
