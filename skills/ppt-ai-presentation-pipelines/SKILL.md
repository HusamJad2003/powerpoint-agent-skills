---
name: ppt-ai-presentation-pipelines
description: "AI slide pipelines: Deep Research, Claude, Gamma, Copilot, Kimi RTL, Napkin .pptx."
---

# PowerPoint AI Presentation Pipelines

Separate **Deep Research + Storylining** from **Bespoke Blank-Canvas Synthesis** so AI-assisted decks stay factual, natively editable, non-templated, and RTL-ready.

> **Zero-Template Mandate (`v9.0`):** Never clone `.pptx`/`.potx` templates, never source SlidesGo/card-grid templates, never call `scene_composer.py` presets, and never repeat a card/column skeleton across slides or projects. Every deck starts from a blank 16:9 canvas with Brand DNA tokens only, synthesizes bespoke A1–A6 primitives from the 830-idea bank (`idea_bank.py --synthesize`) into a validated `blueprint.json` (`blueprint_gate.py`), builds from scratch with `ooxml_primitives.py`, and must pass `anti_template_gate.py` + `office/validate.py --strict`.

> **Protocol:** [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) · **Idea Bank (`94` mapped ideas):** `python scripts/pptx_toolkit/idea_bank.py --synthesize --topic "<topic>" --slides <N> --exclude-history` (see [`powerpoint_ideas_bank.json`](../../data/powerpoint_ideas_bank.json))

## Golden 3-Step Bespoke Pipeline (`v9.0`)
1. **Research & Facts:** Deep Research (Gemini/ChatGPT) or verified PDFs/CSVs (flag confidential data for local/enterprise Copilot!).
2. **Storyline & Blueprint:** Claude / ChatGPT (`SCQA`, 1 Action Title + `content_metaphor`) + `idea_bank.py --synthesize` → emit `blueprint.json` and pass `blueprint_gate.py` *before* rendering.
3. **Bespoke Render (Blank Canvas):** Build native `.pptx` from a blank 16:9 canvas via `ooxml_primitives.py` (or use **Napkin AI** `.pptx` vector exports, **Nano Banana 2** 2-pass empty-BG + native overlay, **Kimi Slides** Arabic RTL `Adaptive Mode` + `Embedded Fonts`, **Copilot** `@PowerPoint`, **Julius/AnyGen**, or **Gamma** `Brief` strictly as draft inputs rebuilt without card-grid repetition).

## Critical Guards
- **NEVER** clone `.pptx`/`.potx` templates, source SlidesGo templates, or instruct AI to "reuse Slide Master layouts / never build from a blank slide" — new decks always start on a blank 16:9 canvas with Brand DNA tokens only.
- **NEVER** assume Gamma/Canva charts are live editable, expect Gemini Canvas HTML to be `.pptx`, upload confidential records to consumer clouds, or run Word's `Export to PowerPoint` in Desktop Word.
- **Verify in desktop PowerPoint + QA gates:** Run `anti_template_gate.py` + `office/validate.py --strict`; verify embedded fonts, RTL/CJK/BiDi shaping, stripped free-tier watermarks, regrouped Copilot animations, and source-checked numbers/units.

## Full Reference
- [ai-deck-workflows.md](./references/ai-deck-workflows.md) — Full tool matrix (16+ tools), bespoke synthesis prompts, RTL fixes & archived skill guide.
