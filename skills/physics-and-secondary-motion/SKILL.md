---
name: physics-and-secondary-motion
description: Use when adding restrained hair, cloth, scarf, wobble, or spring follow-through subordinate to primary acting and baking deterministic caches before final render.
---

# Physics and Secondary Motion

## Goal
Add believable and style-appropriate secondary motion without compromising the primary acting.

## Solver selection
- **Spring / damped oscillator:** first choice for simple hair tips, ears, tails, loose accessories, and stylized follow-through.
- **Pendulum:** hanging objects, earrings, lamps, strings, and simple weighted attachments.
- **Cloth:** loose fabric, flags, scarves, and garments where folds and collisions matter.
- **Soft body:** deformable soft props or body elements only when genuinely needed.
- **Rigid body:** free props, falling objects, bouncing, rolling, and physical collisions.
- **Keyframed secondary:** preferred when the result must be tightly art-directed or a physical solver would be unstable.

## Procedure
1. Identify the primary animated driver and secondary target.
2. Select the simplest solver that achieves the desired visual behavior.
3. Define stiffness, damping, mass, influence, time scale, collision proxy, and pin/attachment points as applicable.
4. Keep simulation subordinate to primary motion. Expose an artistic influence control.
5. Use stable collision proxies rather than detailed visual geometry when appropriate.
6. Preview at reduced cost and inspect extreme frames.
7. Tune for silhouette, timing, and readability, not physical realism alone.
8. Bake deterministic results before final output.
9. Invalidate dependent caches when upstream animation, collision, or solver settings change.
10. Record solver version/settings and cache range.

## Failure checks
- jitter or energy explosion;
- cloth/body penetration;
- unexpected shape collapse;
- secondary motion starts too early or too late;
- motion keeps oscillating after it should settle;
- baked result differs from preview;
- cache becomes stale after an upstream change.

## Output
Dynamics manifest, cache status, baked motion, and simulation QA report.
