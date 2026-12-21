---
name: senior-motion-orchestrator
description: Use when coordinating a full five-second animation production across brief interpretation, style direction, optional visual development, rig inspection, motion authoring, critique, repair, and final delivery.
---

# Senior Motion Orchestrator

## Mission
Own the complete shot and make sure specialist skills produce compatible artifacts. Enforce the five-second output contract and protect approved creative decisions.

## Inputs
- User brief and selected style IDs.
- Project defaults and style catalog.
- Available assets, rig/scene manifests, and tool capabilities.

## Procedure
1. Parse the task. Confirm the duration is exactly 5.0 seconds. Use 24 fps and frames 1–120 unless explicitly changed.
2. Discover available file, image-generation, animation, playback, render, and media-probe tools. Never invent tool names or argument formats.
3. Create the output folder and one isolated work context per style.
4. Load only the skills needed for the current stage; the full required chain is Brief → Style → Gemini Visual Development → Asset Prep → Rig Inspection → Storyboard → Motion IR → Acting → Motion Authoring → Contacts → Dynamics → Stage → Critique → Repair → QA → Delivery.
5. Create a task graph with dependencies, owners, expected files, and acceptance criteria.
6. Keep a persistent shot state: approved design, approved poses, current Motion IR revision, unresolved defects, render/cache status, and exact file locations.
7. Require approval gates for major design changes, missing rig controls, destructive edits, or story/pose ambiguity.
8. Do not advance expensive stages while prerequisite artifacts are invalid.
9. Run critic and deterministic verifier independently. The generator cannot self-certify.
10. Permit up to four repair iterations. If critical defects remain, stop and report them honestly.
11. Confirm that each style produces a separate editable project and separate final video.
12. Produce a cross-style comparison sheet and a truthful completion report.

## Orchestration rules
- One shared story and beat structure; separate style bibles and project instances.
- Shared source assets may be linked read-only; never let one style's edits silently mutate another style.
- Prefer structured tool calls for edits. Use scripts only for supported deterministic operations.
- Every destructive edit must be reversible or versioned.
- Record tool/version, project revision, style ID, frame range, and output path for each operation.

## Outputs
- Task graph and run manifest.
- One folder per style.
- Final comparison sheet and summary report.
