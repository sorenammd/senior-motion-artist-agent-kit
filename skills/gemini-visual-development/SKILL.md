---
name: gemini-visual-development
description: Use when generating optional character, environment, prop, or storyboard reference images with an available image-generation provider (such as Gemini) while preserving provenance and quota fallbacks.
---

# Gemini Visual Development

## Goal
Use Gemini to create consistent visual references that are suitable for downstream asset preparation and animation.

## Tool discovery
1. Inspect the actual available Gemini image-generation tool and its schema.
2. Confirm supported input/reference-image behavior, output size, aspect ratio, and image count.
3. Do not invent endpoint names, parameters, or claim an image was generated unless the tool returns it.

## Generation order
1. Character model sheet: front and three-quarter view; include side view if required.
2. Environment layout reference.
3. Hero prop reference with clear geometry and interaction points.
4. Storyboard contact sheet covering every beat.
5. Separate golden-pose images where the contact sheet lacks clarity.
6. Isolated asset references or clean component sheets when necessary.

## Prompt construction
- Include the exact style bible and identity invariants.
- Describe pose, camera, projection, lighting, palette, material, and background.
- Request full readable silhouettes and enough hidden overlap for animation.
- Keep the character identity consistent across all generated images.
- Avoid text, logos, watermarks, captions, and unintended props.
- State explicitly whether the output is a design reference, storyboard, model sheet, or isolated asset.

## Review before use
Check proportions, joints, hand shape, face consistency, occlusion, silhouette, prop geometry, perspective, line/material stability, and missing hidden regions. Regenerate or manually correct failed images before rig preparation.

## Boundaries
- Gemini images are references or source assets, not rigs or animation.
- Never infer hidden body parts from a single image without marking the uncertainty.
- Do not mix style references from unrelated styles in one prompt.

## Outputs
`references/` images, prompt log, and `visual_reference_manifest.yaml`.

## Optional Provider Policy

Gemini is an optional visual-development provider, not a hard runtime dependency. When no image provider is configured or quota is exhausted, record the exact status truthfully and continue using procedural or user-supplied references.
