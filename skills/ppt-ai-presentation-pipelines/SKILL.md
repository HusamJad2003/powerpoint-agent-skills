---
name: ppt-ai-presentation-pipelines
description: "AI slide pipelines: Deep Research, Claude, Gamma, Copilot, Kimi RTL, Napkin .pptx."
---

# PowerPoint AI Presentation Pipelines

Separate **Deep Research + Storylining** from **Visual Rendering** so AI decks stay accurate, editable, and RTL-ready.

> **Protocols:** [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) · [`GAMMA_STYLE_DIAGRAMS.md`](../../docs/guides/GAMMA_STYLE_DIAGRAMS.md)

## Golden 3-Step Pipeline
1. **Research & Facts:** Deep Research (Gemini/ChatGPT) or verified PDFs/CSVs (flag confidential data for local/enterprise Copilot!).
2. **Storyline:** Claude / ChatGPT (`SCQA`, 1 Action Title + 2–4 bullets); approve outline *before* rendering.
3. **Render:** **Gamma** (`Brief`), **Copilot** (`@PowerPoint`), **Kimi Slides** (Arabic RTL `Adaptive Mode` + `Embedded Fonts`), **Napkin AI** (export **`.pptx`**, not `.png`!), **Nano Banana 2** (2-pass empty-BG + native text), **Canva**, **PopAI**, **Julius/AnyGen**, or **Word for the Web** (`office.com` only).

## Critical Guards
- **NEVER** assume Gamma/Canva charts are live editable, expect Gemini Canvas HTML to be `.pptx`, upload confidential records to consumer clouds, or run Word's `Export to PowerPoint` in Desktop Word.
- **Verify in desktop PowerPoint:** Slide Master alignment, embedded fonts, RTL/CJK/BiDi shaping, stripped free-tier watermarks, regrouped Copilot animations, and source-checked numbers/units.

## Full Reference
- [ai-deck-workflows.md](./references/ai-deck-workflows.md) — Full tool matrix (16+ tools), prompts, RTL fixes & archived skill guide.
