---
name: ppt-simple-3d-motion-graphics
description: >-
  Native PowerPoint 3D motion graphics without Blender: .glb/.fbx models, 5 3D
  animations (Arrive, Turntable, Swing, Jump & Turn, Leave), beveled isometric
  shapes, 3D flip cards, camera orbits.
---

# Simple 3D Motion Graphics in PowerPoint

Build studio-grade **3D motion graphics** directly inside **Microsoft PowerPoint 2019 / 2021 / Microsoft 365** — no Blender, Cinema 4D, or After Effects needed.

For deep step-by-step recipes, exact lighting/bevel tables, `.glb` optimization limits, 3D Isometric Glowing Pedestals + Neon Rings, 3D Glass Cylinder Liquid Tubes, 3D Editorial Flipping Cards, and 3D Earth/Atom deep-space Turntable/Zoom workflows, read [native-3d-and-depth-tricks.md](./references/native-3d-and-depth-tricks.md).

---

## 5 Native 3D Animations (`Animations > 3D`)

| # | Animation | Category | Best Use Case | Recommended Settings |
| --- | --- | --- | --- | --- |
| 1 | **Arrive** | Entrance | Hero reveal rotating smoothly onto stage | `1.00–1.50 s`, `With Previous` |
| 2 | **Turntable** | Emphasis | Continuous 360° studio product display | `Continuous`, `6.00–12.00 s`, `Repeat: Until End of Slide` |
| 3 | **Swing** | Emphasis | Subtle pendulum wobble on globes/icons | `Small / Subtle`, `2.00–3.00 s`, `Repeat: Until End of Slide` |
| 4 | **Jump & Turn** | Emphasis | Energetic hop + 360° flip for highlights | `1.25–1.75 s`, `On Click` |
| 5 | **Leave** | Exit | Smooth spin-away exit before next topic | `0.75–1.00 s`, `After Previous` |

---

## Fast Workflow (4 Steps)

1. **Insert Lightweight 3D Asset:** `Insert > 3D Models > Stock 3D Models` or load a local **`.glb`** (`< 5–15 MB`, low-poly, `1024×1024` textures).
2. **Frame Camera Consistently:** Open **`3D Model Format > 3D Model Views`** and pick a preset angle instead of eyeballing manual drags. Use **`Bring to Front`** on every slide.
3. **Choose Motion Layer:** Apply a native 3D animation (`Turntable`, `Swing`, etc.) OR duplicate the slide (`Ctrl + D`), rotate/scale the model, and apply **`Transitions > Morph`** (`1.00–1.50 s`).
4. **Upgrade Flat 2D Shapes (Zero Blender):** Open **`Format Shape > Effects > 3-D Format`** — add `Top Bevel: Circle (6×4 pt)`, `Depth: 12–36 pt`, `Material: Plastic/Matte`, `Lighting: Three Point (30°–45°)`, and `3-D Rotation: Isometric Top Up`.

---

## Official Microsoft References

- [Get creative with 3D models](https://support.microsoft.com/office/get-creative-with-3d-models-b4923a10-f0ae-4ab6-b258-ba5e13d2a45d)
- [3D animation effects in PowerPoint](https://support.microsoft.com/office/3d-animation-effects-in-powerpoint-744319d6-5cfa-4ebf-8461-8d070bdaff96)

---

## ALWAYS DO / NEVER DO

### ALWAYS DO
- **ALWAYS** prefer `.glb` (Binary glTF 2.0) under `5–15 MB` for smooth 60 FPS embedded playback.
- **ALWAYS** click **`Animations > Add Animation`** when combining `Turntable` with a `Motion Path`.
- **ALWAYS** use **`3D Model Views`** presets when syncing multi-slide camera orbits.
- **ALWAYS** set **`Bring to Front`** on 3D models across every slide in a Morph sequence.
- **ALWAYS** apply `Transitions > Morph` on **both** slides of a 3D Flipping Card if navigating backward during Q&A.
- **ALWAYS** remove chart outlines (`No Outline`) after Paste Special > Ungroup for 3D staircase pie infographics.

### NEVER DO
- **NEVER** click directly inside the main Animations gallery to stack a second effect — it overwrites the first 3D animation.
- **NEVER** place a semi-transparent overlay rectangle in front of a 3D model — it dulls PBR shading and clips mid-rotation.
- **NEVER** Morph two *different* `.glb` model files together; PowerPoint only rotates the *same* 3D object across slides.
- **NEVER** rely on unoptimized `.fbx` files when `.glb` is available; some Office security updates restrict embedded `.fbx` behavior.
- **NEVER** stack multiple active heavy 3D models on a single slide transition — convert secondary silhouettes to static Pictures (`Ctrl + V > Picture`).

---

## Protocol & Verification Gate

Follow [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) for multilingual execution, 2-round intake (Fast-Track skip + Pre-Build Brief), and Anti-AI-Slop rules.

- **Intake focus:** Confirm (1) asset (`.glb`, beveled isometric shapes, 3D flip cards, glass cylinders, globe/orbit), (2) matte/metallic/editorial/dark + Three-Point `30°–45°` lighting, (3) language/RTL flip copy, (4) views (`Isometric Top Up`), bevel `6×4 pt`, depth `12–36 pt`, `Bring to Front`, (5) native 3D anim / `1.0–1.5 s` orbit / clockwise vs. CCW / two-way return Morph, (6) Office 365/2021/2019 & `< 5–15 MB` `.glb` cap.
- **RTL & extruded text:** Mirror flip layouts, pedestal numbering, callouts, and model offset (model left, `rtl="1"` copy right) — never mirror branded `.glb` geometry blindly; keep cursive Arabic/Urdu and dense CJK flat-faced (subtle bevel only) so lighting keeps strokes crisp; zero `byChar` on cursive scripts.
- **Verify:** `.glb` `< 5–15 MB` (no restricted `.fbx`), same instance Morph-paired & `Bring to Front` across slides, no scrim over PBR models, stacked effects via `Add Animation`, bidirectional Morph on both flip slides, 60 FPS `Shift+F5` playback. Handoff via [`powerpoint-studio-orchestrator`](../powerpoint-studio-orchestrator/SKILL.md).
