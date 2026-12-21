---
name: stage-camera-and-environment
description: Use when staging room layouts, clean-plate backdrops, layered depth/parallax planes, camera projection and framing, lighting, and subtle environmental life.
---

# Stage, Camera, and Environment

## Goal
Build a readable stage that supports the acting and remains spatially coherent.

## Procedure
1. Inspect stage bounds, coordinate axes, world scale, camera projection, and layer conventions.
2. Separate character-local depth order from world/stage depth.
3. Organize environment into far background, background, midground, action plane, foreground, and FX layers.
4. Place props with explicit anchors and collision proxies.
5. Define ground/contact planes and safe camera bounds.
6. Choose orthographic projection for flat 2D by default; use perspective only when required by the style or 2.5D staging.
7. Add parallax only when it enhances depth; prevent character-part scale drift and layer intersections.
8. Animate ambient elements sparingly: wind, leaves, clouds, curtains, water, smoke, fire, or particles as appropriate.
9. Keep camera motion motivated and stable; avoid gratuitous movement.
10. Inspect occlusion and camera framing over the full shot.

## Output
Scene manifest, camera plan, depth map, prop anchors, and stage preview.
