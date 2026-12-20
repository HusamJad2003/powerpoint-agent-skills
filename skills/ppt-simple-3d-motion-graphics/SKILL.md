---
name: ppt-simple-3d-motion-graphics
description: "Native PowerPoint 3D: .glb models, 5 animations, bevels, flip cards, orbits."
---

# Simple 3D Motion Graphics in PowerPoint

Native 3D depth without Blender: `.glb`/`.fbx` models, 5 native animations, beveled isometric shapes, and **3D camera orbits**.

> **Protocol:** [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md)

## When to Use
- Product spins (`Arrive`, `Turntable`, `Swing`, `Jump & Turn`, `Leave`), 3D flipping photo cards, glass cylinders, or camera orbit Morph decks.
- Extruding 2D shapes into isometric pedestals/cards using `3-D Format`.

## Core Parameters & Guards
- **Assets:** Keep `.glb` **`< 5–15 MB`** (avoid restricted `.fbx`); keep model `Bring to Front` on every Morph-paired slide — never slap scrims *over* PBR models.
- **Depth defaults:** `Top Bevel: Circle 6×4 pt` · `Depth: 12–36 pt` · `Isometric Top Up` · Three-Point `30°–45°` lighting · `1.0–1.5 s` Morph.
- **RTL & text:** Mirror card flips, pedestal numbering, and offset (model left, `rtl="1"` copy right); never mirror branded `.glb` geometry blindly; keep cursive Arabic/Urdu & dense CJK flat-faced (subtle bevel only).
- **Verify:** Bidirectional Morph on both flip slides, `Add Animation` for stacking, 60 FPS `Shift+F5`.

## Full Reference
- [native-3d-and-depth-tricks.md](./references/native-3d-and-depth-tricks.md) — Materials, lighting, flip cards, orbits & archived skill guide.
