# Benchmark V2 — Empty Ceramic Mug Grip, Slip, and Two-Hand Catch (5.0 s)

Interaction stress-test benchmark designed to expose grip drift, missing anticipation, poor weight transfer, and superficial style presets:

| Frames | Time | Beat |
|---:|---:|---|
| 1–12 | 0.00–0.50 s | Establish |
| 13–30 | 0.50–1.25 s | Approach |
| 31–42 | 1.25–1.75 s | Notice / decide |
| 43–60 | 1.75–2.50 s | Reach / grip |
| 61–78 | 2.50–3.25 s | Lift |
| 79–96 | 3.25–4.00 s | Slip / alarm |
| 97–108 | 4.00–4.50 s | Catch / stabilize |
| 109–120 | 4.50–5.00 s | Relief / hold |

In the reference Blender 5.3.1 run (11 styles, analytical 2-bone XZ IK with explicit semantic contact anchors, blind Gate-5b re-critique):

- **Average weighted score:** `74.6` (pre-repair) → **`87.3 / 100`** (post-repair)
- **Standing:** 6 `PASS`, 5 `PASS_WITH_WARNINGS`, 0 `FAIL` (all ≥ `82.0 / 100`)
- **Scale-normalized contact metrics:** handle grip `<= 0.0016 ch`, lift drift `0.0000 ch`, catch `<= 0.0073 ch`, slip tilt `~41.25°`–`43.76°`
- **Limitation:** Headless environment — no live 24 fps GUI playback was recorded.

Raw renders, `.blend` projects, and reference images are excluded from this public repository.
