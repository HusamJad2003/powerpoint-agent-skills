---
name: ppt-compound-scenes-and-choreography-bank
description: Orchestrates 20 compound transitions, 20 scene_composer scenes (incl. On-Click Radial Bloom, Parallax, SCQA, Infinite Zoom), 3D depth, kinetic loops, and anti-repetition gates.
---

# ppt-compound-scenes-and-choreography-bank *(v8.4 — Skill #29)*

Master choreography skill pairing **multi-mechanic compound transitions**, **Brand-DNA 20-scene blueprints**, **native `<p:timing>` On-Click Radial Bloom & Waterfalls**, **3-Layer Parallax**, **SCQA/MECE**, **Infinite Zoom**, and **stage delivery hooks**.

## 5-Step Choreography Workflow
1. **Query Verified Ideas First:** Run `python scripts/pptx_toolkit/idea_bank.py --recommend --sector <sector> --mode <live|preread|kiosk> --slides <N> [--rtl]` to build a **zero-repeat** storyboard backed by curated video techniques.
2. **Pick Distinct Scenes (20 Flagship Archetypes):** Inspect `python scripts/pptx_toolkit/scene_composer.py --list-scenes` and assign **unique** archetypes per section — NEVER repeat a static hub-and-spoke or equal-column grid across unrelated slides!
3. **Chain Compound Mechanics (`2–4` Per Climax):** Pair **Morph** (`byObject`) + **3-Layer Differential Parallax (`1.0× / 1.6× / 2.2×`)** + **On-Click Radial Bloom from Behind Center Circle (`<p:timing>` Zoom + Motion Path)** + **SCQA Gray+1-Accent & MECE Trees** + **Infinite Zoom Portals** + **Split-Curtain Doors** + **3D Bevels/Flips**.
4. **Enforce Arabic RTL & OOXML Safety:** Use ONLY `<p159:morph option="byObject"/>` or `byWord` with `<mc:Fallback><p:fade/></mc:Fallback>` — **NEVER `byChar`** on cursive Arabic/Persian/Urdu/Indic text! Mirror coordinates right-to-left (`x_rtl = W - x - w`), keep `!!` Morph names pure ASCII, and forbid Arabic Presentation Forms (`U+FB50–U+FDFF`, `U+FE70–U+FEFF`).
5. **Pair Visuals with Stage Craft:** Match every hero reveal with a **5-Second Silence Hook**, scannable `3–5` word Speaker Notes cues, and `<N> + Enter` backup Q&A jumps.

## Core Guardrails (`v8.4`)
- **Zero Static Layout Repetition (`check_layout_repetition`):** Enforced automatically by `office/validate.py --strict` — catches duplicate static hub-and-spoke or repeated card-grid templates across unrelated slides!
- **On-Click Radial Emergence Law:** Peripheral cards around a central circle MUST be built as `<p:grpSp>` behind the front hub circle with canonical `<p:timing>` Zoom (`presetID="23"`) + Motion Path (`presetID="51"`, `decel="85000"`) so each click blooms 1 card out from inside the circle.
- **Complete Sequence Traversal Law:** Traverse **every** sibling in `!!orbit_`, `!!lens_`, `!!tab_`, `!!drawer_`, `!!acc_`, or `!!card_` Morph families (e.g., 5 grants = 5 orbit slides!).
- **BiDi & Chart Axes:** Split mixed Latin/codes to `lang="en-US"` runs; use **` · `** / **` — `** instead of `(...)` in Arabic chart `<c:cat>` labels; **zero `byChar` Morph** on cursive RTL.
- **Parametric Financial Storytelling:** When unit prices are TBD, define symbolic variables (`R, N, K, H, C_tr, C_log, α, F, p`), governing equations, a worked example & `R × N` sensitivity grid.
- Never group (`Ctrl+G`) a 2D picture onto a 3D `.glb`; keep entrances `0.45–1.50 s`; validate with `office/validate.py --strict` + `brand_dna.py --audit-pptx --strict`.

## References
- [compound-transitions-and-scene-recipes.md](./references/compound-transitions-and-scene-recipes.md) — 20 compound transitions, 20 `scene_composer.py` blueprints & 12 delivery playbooks.
- [COMPOUND_SCENES_AND_MOTION_ATLAS.md](../../docs/guides/COMPOUND_SCENES_AND_MOTION_ATLAS.md) — Full 5-section flagship atlas.
