---
name: ppt-simple-3d-motion-graphics
description: "Native PowerPoint 3D: .glb models, 5 animations, bevels, flip cards, orbits."
---

# Simple 3D Motion Graphics in PowerPoint

Bespoke native 3D depth without Blender: `.glb` models, 5 native animations, extruded `<a:scene3d>` / `<a:sp3d>` geometry, and **3D camera orbits** authored from scratch via `ooxml_primitives.py`.

> **Protocol:** [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md)
> **Zero-Template Mandate (`v9.0`):** Never clone `.pptx`/`.potx` templates, never call `scene_composer.py` presets, and never repeat a card/column skeleton across slides or projects. Every deck starts from a blank 16:9 canvas with Brand DNA tokens only, synthesizes bespoke A1–A6 primitives from the 830-idea bank (`idea_bank.py --synthesize`) into a validated `blueprint.json` (`blueprint_gate.py`), builds from scratch with `ooxml_primitives.py`, and must pass `anti_template_gate.py` + `office/validate.py --strict`.

## Bespoke 3D Synthesis & Idea-DNA (60 Bank Ideas)
- **Idea Bank Link (`60` mapped ideas):** Synthesize bespoke 3D focal devices and camera choreography from `data/powerpoint_ideas_bank.json` via `python scripts/pptx_toolkit/idea_bank.py --synthesize --topic "<topic>" --slides N` (maps to **A1**: Exploded Isometric Z-Stack, Radial/Orbital Field; **A2**: 3D `.glb`/Perspective Object, Sculpted Vector/Liquid Tube; **A3**: `<a:scene3d>` Flip/Explode).
- **Programmatic `<a:scene3d>` / `.glb` Builds:** Emit `<a:scene3d>` cameras and `<a:sp3d>` bevel/extrusion XML from scratch via `scripts/pptx_toolkit/ooxml_primitives.py` (with `morph_group_id` in `blueprint.json` for multi-slide orbits/flips) — never call `scene_composer.py` canned 3D scenes.

## When to Use
- Bespoke product spins (`Arrive`, `Turntable`, `Swing`, `Jump & Turn`, `Leave`), 3D flipping editorial objects, sculpted glass cylinders, or camera orbit Morph sequences.
- Extruding custom 2D vector geometry into isometric pedestals/layers using `<a:scene3d>` + `<a:sp3d>` (`3-D Format`).

## Core Parameters & Guards
- **Assets:** Keep `.glb` **`< 5–15 MB`** (avoid restricted `.fbx`); keep model `Bring to Front` on every Morph-paired slide — never slap scrims *over* PBR models.
- **Depth defaults:** `Top Bevel: Circle 6×4 pt` · `Depth: 12–36 pt` · `Isometric Top Up` · Three-Point `30°–45°` lighting · `1.0–1.5 s` Morph.
- **RTL & text:** Mirror card flips, pedestal numbering, and offset (model left, `rtl="1"` copy right); never mirror branded `.glb` geometry blindly; keep cursive Arabic/Urdu & dense CJK flat-faced (subtle bevel only).
- **Verify:** Bidirectional Morph on both flip slides, `Add Animation` for stacking, 60 FPS `Shift+F5`.

## Full Reference
- [native-3d-and-depth-tricks.md](./references/native-3d-and-depth-tricks.md) — Materials, lighting, flip cards, orbits & archived skill guide.
