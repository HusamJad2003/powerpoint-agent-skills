---
name: ppt-simple-3d-motion-graphics
description: >-
  Guides creation of simple 3D motion graphics ("3D موشن جرافيكس البسيط") directly
  inside Microsoft PowerPoint without Blender: inserting lightweight .glb/.fbx 3D
  models, applying all 5 native 3D animations (Arrive, Turntable, Swing, Jump &
  Turn, Leave), converting flat 2D shapes into 3D beveled/isometric objects,
  building 3D flipping photo cards, floating Instagram/Neumorphic cards, 3D
  glowing charts, and 3D camera orbit Morph sequences. Use when the user asks for
  3D PowerPoint slides, rotatable 3D models, simple 3D motion graphics, or
  depth/bevel/perspective effects without external 3D software.
---

# Simple 3D Motion Graphics in PowerPoint (`3D موشن جرافيكس البسيط`)

Build studio-grade **3D motion graphics** directly inside **Microsoft PowerPoint 2019 / 2021 / Microsoft 365** — no Blender, Cinema 4D, or After Effects needed.

For deep step-by-step recipes, exact lighting/bevel tables, `.glb` optimization limits, and card-flip coordinates, read [native-3d-and-depth-tricks.md](./references/native-3d-and-depth-tricks.md).

## 5 Native 3D Animations (`Animations > 3D` | `حركات > ثلاثي الأبعاد`)

| # | Animation (EN / AR) | Category | Best Use Case | Recommended Settings |
| --- | --- | --- | --- | --- |
| 1 | **Arrive** (`وصول`) | Entrance (دخول) | Hero reveal rotating smoothly onto stage | `1.00–1.50 s`, `With Previous` |
| 2 | **Turntable** (`قرص دوار`) | Emphasis (توكيد) | Continuous 360° studio product display | `Continuous`, `6.00–12.00 s`, `Repeat: Until End of Slide` |
| 3 | **Swing** (`أرجحة`) | Emphasis (توكيد) | Subtle pendulum wobble on globes/icons | `Small / Subtle`, `2.00–3.00 s`, `Repeat: Until End of Slide` |
| 4 | **Jump & Turn** (`قفز والتفاف`) | Emphasis (توكيد) | Energetic hop + 360° flip for highlights | `1.25–1.75 s`, `On Click` |
| 5 | **Leave** (`مغادرة`) | Exit (خروج) | Smooth spin-away exit before next topic | `0.75–1.00 s`, `After Previous` |

## Fast Workflow (4 Steps)

1. **Insert Lightweight 3D Asset:** `Insert > 3D Models > Stock 3D Models` (`إدراج > نماذج ثلاثية الأبعاد > نماذج من المخزون`) or load a local **`.glb`** (`< 5–15 MB`, low-poly, `1024×1024` textures).
2. **Frame Camera Consistently:** Open **`3D Model Format > 3D Model Views`** (`تنسيق النموذج ثلاثي الأبعاد > طرق العرض`) and pick a preset angle instead of eyeballing manual drags. Use `Bring to Front` (`إحضار إلى المقدمة`) on every slide.
3. **Choose Motion Layer:** Apply a native 3D animation (`Turntable`, `Swing`, etc.) OR duplicate the slide (`Ctrl + D`), rotate/scale the model, and apply **`Transitions > Morph`** (`انتقالات > تحويل تدريجي`, `1.00–1.50 s`).
4. **Upgrade Flat 2D Shapes (Zero Blender):** Open **`Format Shape > Effects > 3-D Format`** (`تنسيق الشكل > تأثيرات > التنسيق ثلاثي الأبعاد`) — add `Top Bevel: Circle (6×4 pt)`, `Depth: 12–36 pt`, `Material: Plastic/Matte`, `Lighting: Three Point (30°–45°)`, and `3-D Rotation: Isometric Top Up`.

## Official Microsoft References

- [Get creative with 3D models](https://support.microsoft.com/office/get-creative-with-3d-models-b4923a10-f0ae-4ab6-b258-ba5e13d2a45d)
- [3D animation effects in PowerPoint](https://support.microsoft.com/office/3d-animation-effects-in-powerpoint-744319d6-5cfa-4ebf-8461-8d070bdaff96)

## ALWAYS DO / NEVER DO

### ALWAYS DO
- **ALWAYS** prefer `.glb` (Binary glTF 2.0) under `5–15 MB` for smooth 60 FPS embedded playback.
- **ALWAYS** click **`Animations > Add Animation`** (`إضافة حركة`) when combining `Turntable` with a `Motion Path`.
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
