---
name: ppt-data-charts-and-infographics
description: PowerPoint charts, By Series reveals, 360×% donuts, Morph bars, ribbons, timelines.
---

# Data Charts & Animated Infographics

Story-focused bespoke native `<c:chart>` visuals, exact-angle KPI rings, Morph bars, and custom data-driven infographics — zero card-grid templates.

> **Zero-Template Mandate (`v9.0`):** Never clone `.pptx`/`.potx` templates, never call `scene_composer.py` presets, and never repeat a card/column skeleton (including Gamma-style uniform card grids) across slides or projects. Every deck starts from a blank 16:9 canvas with Brand DNA tokens only, synthesizes bespoke A1–A6 primitives from the 830-idea bank (`idea_bank.py --synthesize`) into a validated `blueprint.json` (`blueprint_gate.py`), builds from scratch with `ooxml_primitives.py`, and must pass `anti_template_gate.py` + `office/validate.py --strict`.

> **Protocol:** [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) · **Idea Bank (`39` mapped ideas):** `python scripts/pptx_toolkit/idea_bank.py --synthesize --topic "<topic>" --slides <N> --exclude-history` (see [`powerpoint_ideas_bank.json`](../../data/powerpoint_ideas_bank.json))

## When to Use & Primitive Mapping (`A5` / `A2` / `A3`)
- **A5 Data / Narrative Form:** `SCQA Answer-First Chart`, `MECE Waterfall/Bridge`, `Direct-Label Trend`, `Before→After State Shift`, `Journey/Process Rig`, `Spatial/Map Pin`, `Paradox Split`, `Evidence Dossier`.
- **A2 Visual Focal Device & A3 Motion:** Editable native `<c:chart>` (`Native Spotlight Chart`: Gray context + Top-N accent helper series animated `By-Series Chart Build`), **`360 × %`** spinning Donut KPIs (`75% = 270°`), **`180° × Ratio`** `Counterweight Gauge` (mirror counterweight needle), or `Sculpted Vector/Liquid Tube` 3D Glass Tube fills (`height ÷ 10`).
- Zero-baseline Morph bars (`0.85 cm`/10%) / masked Fly-In, SmartArt-to-shape cycles, 3D staircase pies, ribbons, and bespoke timelines built via `ooxml_primitives.py`.

## Core Rules & Guards
- **Axes before data:** Orient audience (`With Previous`) before highlighting values (`On Click`); stick strictly to **`Appear`**, **`Fade`**, or **`Wipe`** (zero `Bounce`/`Swivel`).
- **Keep native & anti-card:** Build real `<c:chart>` XML via `ooxml_primitives.py` or PowerPoint's Chart Data Editor — never flatten to dead PNGs and never wrap charts inside repeated rounded-rect card templates; zero `Shape Outline` on baseline masks; `Ctrl+G` icon + slice before rotating; use **`Add Animation`**.
- **RTL:** Reverse timelines/cycles/bars (`Values in reverse order`) right→left, `rtl="1"`, isolate LTR tickers (`YoY +14.2%`, `Q4`), no `byChar` on cursive labels.

## Full Reference
- [charts-donuts-and-infographics.md](./references/charts-donuts-and-infographics.md) — Step-by-step math, gauge rigs, glass tubes & archived skill guide.
