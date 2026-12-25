---
name: powerpoint-studio-orchestrator
description: Master PowerPoint Brand DNA studio, 830-idea A1-A6 synthesizer, zero-template blueprint gate, and 28-specialist router.
---

# PowerPoint Studio Orchestrator (`v9.0` Zero-Template)

**Brand DNA**, **830-idea A1–A6 synthesizer**, and **blank-canvas bespoke composition hub** routing all **28 specialist skills** (`v9.0`, **29 total**) + [`scripts/pptx_toolkit/`](../../scripts/pptx_toolkit/).

> [`Protocol`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) · [`Atlas`](../../docs/guides/COMPOUND_SCENES_AND_MOTION_ATLAS.md) · [`830 Ideas`](../../docs/guides/POWERPOINT_750_IDEAS_MASTER_CATALOG.md) · [`Guide PDF`](../../docs/PowerPoint_Agent_Skills_Complete_Guide_EN.pdf)

> **Zero-Template Mandate (`v9.0`):** Never clone `.pptx`/`.potx` templates, never call `scene_composer.py` presets, never stamp repeated `add_chrome()` header/pill/footer frames, and never repeat a card/column skeleton across slides or projects. Every new deck starts from a blank 16:9 (`13.333" × 7.5"`) canvas with Brand DNA tokens only, synthesizes bespoke A1–A6 primitives from the 830-idea bank (`idea_bank.py --synthesize`) into a validated `blueprint.json` (`blueprint_gate.py`), builds from scratch with `ooxml_primitives.py`, and must pass `anti_template_gate.py` + `office/validate.py --strict`.

## 5-Step Zero-Template Studio Workflow
1. **Brand DNA:** Inspect logo (`read_file`) + `brand_dna.py <logo> --out-theme theme.json --out-dna brand_dna.json`.
2. **5 Questions:** Auto-infer language/RTL/`16:9`/WCAG (1-line confirm). Ask decision/skeptic, vibe/cliché, room physics, real proof, and 1–2 climax slides.
3. **Synthesize Idea-DNA & Lock `blueprint.json` (Mandatory Pre-Build Gate):** Run `python scripts/pptx_toolkit/idea_bank.py --synthesize --topic "<q>" --slides N --mode <live|preread|kiosk> [--rtl] [--exclude-history]` to draw **2–3 distinct ideas/slide** spanning **>=4 of 7 categories** across all 830 ideas. Compose per-slide **A1–A6 primitives** (Spatial Topology, Visual Focal Device, Motion/OOXML, Typography, Data Form, Surface/Lighting) with unique `(A1, A2)` pairs, explicit `content_metaphor`, `unswappable_rationale`, and optional `morph_group_id`. Validate via `python scripts/pptx_toolkit/blueprint_gate.py blueprint.json` **before writing slide code**.
4. **Route & Build From Scratch (1 → 29 · Blank Canvas + `ooxml_primitives.py`):**
   - **D1 Design (9):** `color-theory`, `typography`, `layout-grids`, `consulting-slides`, `slide-master` (Brand DNA tokens only), `glassmorphism`, `data-charts`, `merge-shapes`, `ribbon-buttons`.
   - **D2 Motion (8):** `morph`, `simple-3d`, `motion-paths`, `parallax`, `3d-showcase-deck-generator`, [`compound-scenes`](../ppt-compound-scenes-and-choreography-bank/SKILL.md) (#29), `creative-typography`, `multimedia-video`.
   - **D3 Interactive (3):** `slide-zoom`, `interactive-quizzes`, `spinning-wheel-and-3d-games`.
   - **D4 AI/Data/Code (5):** `excel-linked-charts`, `python-ooxml-vba`, `ai-presentation-pipelines`, `vba-macros` (#27), [`ooxml-qa-toolkit`](../ppt-ooxml-qa-and-template-toolkit/SKILL.md) (#28).
   - **D5 Delivery (3):** `pitch-decks`, `presenter-delivery`, `mobile-tablet-and-web-decks`.
5. **Critique & QA (`v9.0` Hard Gates):** `slide_text.py --check-placeholders`, `anti_template_gate.py out.pptx --blueprint blueprint.json --record-history`, `office/validate.py --strict`, `brand_dna.py --audit-pptx --strict`, `thumbnail.py`. Enforce:
   - **Anti-Template & Anti-Slop Gates (`anti_template_gate.py`):** Blocks Spatial Jaccard/IoU `>= 0.55` on unrelated slides, `>1` uniform N-card grid per deck, Bento `max_area/min_area < 1.8`, stamped `add_chrome()` header/footer repetition, canvas polarity stagnation, cross-project history overlap `>= 30%`, and template cloning.
   - **Complete Sequence Traversal:** Traverse 100% of siblings in Orbit/Tabs/Drawers/Lens Morph families (`morph_group_id`).
   - **RTL/BiDi & Parametric Safety:** Run-level `lang="en-US"`/`"ar-SA"` splits, **` · ` / ` — `** in Arabic chart axes (never `(...)`), zero `byChar` Morph on cursive scripts, and symbolic formulas + worked example when prices are TBD.

## References
- [master-creative-brief-interview.md](./references/master-creative-brief-interview.md) — Brand DNA audit, 5 questions, 8 sectors & `blueprint.json` rubric.
- [global-language-typography-matrix.md](./references/global-language-typography-matrix.md) — LTR/RTL/CJK/Indic font slots & locale rules.
