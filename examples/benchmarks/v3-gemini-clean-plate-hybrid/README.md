# Benchmark V3 — Gemini Clean-Plate Hybrid Experiment (5.0 s)

Evaluated a **hybrid strategy** across 4 showcase styles (`silhouette_shadow_puppet`, `hand_drawn_cel_2d`, `paper_cutout_stop_motion`, `pixel_art_2d`):

- **Environment:** Seamless mug-free clean plates derived from generated visual-development references (no procedural replacement rooms).
- **Character & prop motion:** Fully rigged, deterministic Blender 5.3.1 2-bone XZ IK characters and empty mugs aligned to the painted tabletop and rug coordinates, with packed backdrops inside each `.blend`.

### Key lesson encoded into this kit

Generated clean plates can markedly elevate environment specificity, mood, and surface craft compared with minimal procedural rooms. They **do not** replace rigged character motion, explicit contact geometry, timing, or camera continuity checks.

### Measured reference results (120 frames, 24 fps, 1920×1080, H.264 `yuv420p`, no audio)

| Style | `dup_pairs` (`on_2s`) | `grip_ch` | `lift_ch` | `catch_ch` | `stab_ch` | Slip tilt | `.blend` reopen |
|---|---:|---:|---:|---:|---:|---:|---|
| `silhouette_shadow_puppet` | 60 | `0.0029` | `0.0000` | `0.0038` | `0.0048` | `41.25°` | `ok` (1 packed img) |
| `hand_drawn_cel_2d` | 59 | `0.0025` | `0.0000` | `0.0016` | `0.0045` | `41.25°` | `ok` (1 packed img) |
| `paper_cutout_stop_motion` | 60 | `0.0026` | `0.0000` | `0.0011` | `0.0094` | `41.25°` | `ok` (1 packed img) |
| `pixel_art_2d` | 59 | `0.0022` | `0.0000` | `0.0015` | `0.0040` | `41.25°` | `ok` (1 packed img) |

**Recorded caveat:** In `pixel_art_2d`, shared 56-color `MEDIANCUT` quantization across the full room + character slightly shifted the teal tunic and yellow alarm icon toward desaturated sage and warm cream. No live 24 fps GUI playback was performed in the headless environment.

Raw videos, PNG clean plates, comparison images, and `.blend` files are excluded from this public repository.
