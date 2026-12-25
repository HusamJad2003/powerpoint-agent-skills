---
name: ppt-spinning-wheel-and-3d-games
description: PowerPoint spinning wheels, 8-slice Morph menus, flip cards, and 3D dice games.
---

# Spinning Wheels, Flip Cards & 3D Games

Bespoke zero-wobble Pie-Chart Wheels of Fortune, 8-slice Morph menus, 3D flipping cards, and **6-layer 3D dice** games engineered as custom vector rigs from scratch on a blank 16:9 canvas.

> **Protocol:** [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md)
> **Zero-Template Mandate (`v9.0`):** Never clone `.pptx`/`.potx` templates, never call `scene_composer.py` presets, and never repeat a card/column skeleton across slides or projects. Every deck starts from a blank 16:9 canvas with Brand DNA tokens only, synthesizes bespoke A1–A6 primitives from the 830-idea bank (`idea_bank.py --synthesize`) into a validated `blueprint.json` (`blueprint_gate.py`), builds from scratch with `ooxml_primitives.py`, and must pass `anti_template_gate.py` + `office/validate.py --strict`.

## Bespoke Vector Game Rigs & Idea-DNA (33 Bank Ideas)
- **From-Scratch Vector Game Rigs:** Build every wheel rotor, pointer, 8-slice Morph dial, 3D flip card, and 6-layer dice rig natively from scratch using `<a:custGeom>`, `<a:scene3d>`, `<p159:morph>`, and `<p:timing>` via `scripts/pptx_toolkit/ooxml_primitives.py` — never clone pre-built game `.pptx` templates or uniform card-grid wrappers. Declare `morph_group_id` in `blueprint.json` for multi-frame 8-slice menus and flip-card states.
- **Idea Bank Link (`33` mapped ideas):** Synthesize bespoke game choreography from `data/powerpoint_ideas_bank.json` via `python scripts/pptx_toolkit/idea_bank.py --synthesize --topic "<topic>" --slides N` (maps to **A1**: Radial/Orbital Field, Monumental Centerpiece; **A2**: Sculpted Vector/Liquid Tube, 3D `.glb`/Perspective Object; **A3**: `<a:scene3d>` Flip/Explode, `On-Click Trigger Drawer/Quiz`, `!!` Morph Camera Pan/Zoom).

## When to Use
- Bespoke workshops, raffles, icebreakers, classroom gamification (offline desktop or ClassPoint/web wheels for `30+` live users).
- Rotating circular navigation menus with ungrouped hamburger icons or editorial 3D bio/photo flip cards.

## Core Mechanics & Guards
- **Zero-wobble wheel:** Put equal `1`s in Col B (`8–12` slices), **`Cut > Paste as Picture`** to flatten center pivot, run **`0.50 s` `Spin` (`Until Next Click`)** + same-Trigger **`Appear` brake** (stacked via `Add Animation`).
- **Morph & dice:** `1.00 s` 8-slice Morph menu · `2.00 s` 180° flip card (Morph on **both** slides!) · `dice 1..6` cycling · `On Mouse Click` off.
- **RTL & ASCII IDs:** Mirror 8-slice pointer/reading order, `rtl="1"` card backs, check radial clearance *pre-flatten*, keep IDs ASCII (`Btn_Spin`, `Wheel_Pic`, `Anchor`, `Btn_Roll`, `dice 1..6`), zero `byChar` on cursive.
- **Verify:** `5+` consecutive `Shift+F5` spin/stop clicks checking zero wobble and top-pointer clarity.

## Full Reference
- [wheel-dice-and-cards.md](./references/wheel-dice-and-cards.md) — Exact spin rigs, 3D dice layers, web wheels & archived skill guide.
