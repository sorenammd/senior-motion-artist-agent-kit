---
name: animation-asset-preparation
description: Use when separating reference artwork or clean plates into editable layers, cutouts, sprites, meshes, masks, or parallax depth planes ready for rigging.
---

# Animation Asset Preparation

## Goal
Prepare assets so motion can be authored without visible gaps, broken joints, accidental line overlaps, or irreversible flattening.

## Procedure
1. Identify animated components and their parent/child relationships.
2. Separate character parts only where needed by the chosen animation method: head, torso, upper/lower limbs, hands, feet, hair groups, clothing, facial features, and accessories.
3. For cutout limbs, keep segment centerlines straight in the neutral asset where appropriate; provide hidden overlap beyond joint boundaries.
4. Prepare clean hand substitutions or split palm/finger layers for props when the rig requires them.
5. Separate collar/neck overlaps and shoulder/arm layers to hide gaps during rotations.
6. Preserve facial feature placement and create sufficient alternate drawings for expressions if required.
7. Prepare environment layers by depth: far background, background, midground, action plane, foreground, FX.
8. Record local pivots, origins, parent controls, depth order, alpha mode, and anchor points.
9. Keep originals untouched. Store prepared derivatives with provenance.
10. Run a preflight for missing alpha, clipped parts, duplicated cuffs/stubs, baked directional shadows that break on movement, and insufficient resolution.

## Style adaptation
- Hand-drawn and painterly: preserve line/paint texture; use replacement drawings when deformation would damage artwork.
- Vector: preserve clean paths and shape editability.
- Paper cutout: preserve paper layers, hinges, and material edges.
- Pixel art: preserve integer pixel scale and avoid anti-aliased resampling.
- 3D: retain topology, UVs, materials, and rig-ready volumes.

## Output
Asset manifest, layer map, pivot map, prepared assets, and unresolved asset issues.
