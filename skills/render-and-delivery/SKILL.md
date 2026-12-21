---
name: render-and-delivery
description: Use when baking actions, configuring deterministic renders, encoding H.264 MP4 outputs, packing editable projects, verifying media probes, and writing delivery manifests.
---

# Render and Delivery

## Goal
Produce a professional, verifiable, exactly five-second deliverable per style.

## Procedure
1. Confirm the target render engine and exact version.
2. Confirm frame range. Default: frames 1–120 inclusive at 24 fps.
3. Confirm output resolution, aspect ratio, pixel aspect, color management, alpha handling, and render samples.
4. Bake all simulations and time-dependent caches required for deterministic output.
5. Save the editable project before rendering.
6. Render preview and verify critical frames.
7. Render final image sequence or master video.
8. Encode MP4 using a stable frame rate and suitable pixel format.
9. Probe the final media; verify duration 5.0 seconds, frame count, FPS, dimensions, and audio state.
10. Reopen the editable project and verify that it evaluates without missing assets or invalid caches.
11. Generate manifest with paths, versions, settings, QA state, and SHA-256 where available.
12. Package the style folder without omitting required references or editable source.

## Blender 5.x notes
Probe the exact Blender build and use its supported Action slot, NLA, EEVEE, and compositor APIs. Do not rely on older scripts without compatibility checks. Keep beauty rendering and diagnostic ID/mask rendering separate when the transparency method requires it.

## Output
Final MP4, editable source project, image sequence if requested, preview, manifest, and render log.
