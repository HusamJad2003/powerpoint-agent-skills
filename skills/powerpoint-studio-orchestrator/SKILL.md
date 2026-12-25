---
name: powerpoint-studio-orchestrator
description: Master PowerPoint Brand DNA studio, 830-idea recommender, 20-scene composer, and 28-specialist router.
---

# PowerPoint Studio Orchestrator

**Brand DNA**, **830-idea bank**, and **20-scene composer** hub routing all **28 specialist skills** (`v8.4`, **29 total**) + [`scripts/pptx_toolkit/`](../../scripts/pptx_toolkit/).

> [`Protocol`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) · [`Atlas`](../../docs/guides/COMPOUND_SCENES_AND_MOTION_ATLAS.md) · [`830 Ideas`](../../docs/guides/POWERPOINT_750_IDEAS_MASTER_CATALOG.md) · [`Guide PDF`](../../docs/PowerPoint_Agent_Skills_Complete_Guide_EN.pdf)

## 5-Step Studio Workflow
1. **Brand DNA:** Inspect logo (`read_file`) + `brand_dna.py <logo> --out-theme theme.json --out-dna brand_dna.json`.
2. **5 Questions:** Auto-infer language/RTL/`16:9`/WCAG (1-line confirm). Ask decision/skeptic, vibe/cliché, room physics, real proof, and 1–2 climax slides.
3. **Ideas + Scenes (ZERO Duplicate Archetypes!):** Run `idea_bank.py --recommend --sector <s> --mode <live|preread|kiosk> --slides N [--rtl]` (830 ideas), then assign **distinct** `scene_composer.py` archetypes (20 scenes: **SCQA/MECE**, **3-Layer Parallax**, **On-Click Radial Bloom from Center Circle**, **Split-Curtain**, **Infinite Zoom**, **Asymmetric Bento**, **3D Flip/Tubes/Plates**, **Dark Glassmorphism Climax**, **MECE Waterfall**, **Summary Hub**).
4. **Route (1 → 29 · Zero Repeated Layouts Anywhere in Deck):**
   - **D1 Design (9):** `color-theory`, `typography`, `layout-grids`, `consulting-slides`, `slide-master`, `glassmorphism`, `data-charts`, `merge-shapes`, `ribbon-buttons`.
   - **D2 Motion (8):** `morph`, `simple-3d`, `motion-paths`, `parallax`, `3d-showcase-deck-generator`, [`compound-scenes`](../ppt-compound-scenes-and-choreography-bank/SKILL.md) (#29), `creative-typography`, `multimedia-video`.
   - **D3 Interactive (3):** `slide-zoom`, `interactive-quizzes`, `spinning-wheel-and-3d-games`.
   - **D4 AI/Data/Code (5):** `excel-linked-charts`, `python-ooxml-vba`, `ai-presentation-pipelines`, `vba-macros` (#27), [`ooxml-qa-toolkit`](../ppt-ooxml-qa-and-template-toolkit/SKILL.md) (#28).
   - **D5 Delivery (3):** `pitch-decks`, `presenter-delivery`, `mobile-tablet-and-web-decks`.
5. **Critique & QA (`v8.4` Hard Gates):** `slide_text.py --check-placeholders`, `office/validate.py --strict`, `brand_dna.py --audit-pptx --strict`, `thumbnail.py`. Enforce:
   - **Anti-Repetition Gate (`check_layout_repetition`):** NEVER reuse an identical static hub-and-spoke or equal-column template on two unrelated slides; radial diagrams MUST animate out from behind the center circle (`<p:timing>` Zoom + Motion Path) instead of dumping static cards!
   - **Complete Sequence Traversal:** Traverse 100% of siblings in Orbit/Tabs/Drawers/Lens Morph families.
   - **RTL/BiDi & Parametric Safety:** Run-level `lang="en-US"`/`"ar-SA"` splits, **` · ` / ` — `** in Arabic chart axes (never `(...)`), and symbolic formulas + worked example when prices are TBD.

## References
- [master-creative-brief-interview.md](./references/master-creative-brief-interview.md) — Brand DNA audit, 5 questions, 8 sectors & storyboard rubric.
- [global-language-typography-matrix.md](./references/global-language-typography-matrix.md) — LTR/RTL/CJK/Indic font slots & locale rules.
