---
name: ppt-ai-presentation-pipelines
description: >-
  End-to-end AI slide pipelines separating research/storylining from rendering: Deep
  Research + Claude/ChatGPT + Gamma, Copilot @PowerPoint, Kimi Arabic RTL, Canva,
  PopAI, Napkin AI .pptx, Nano Banana 2, Julius, Word-Web.
---

# PowerPoint AI Presentation Pipelines

Combine **grounded research & consulting storylining** with the right **AI visualization engine** so decks look agency-grade while staying accurate, editable, and **Arabic RTL-ready**.

---

## Golden Rule: Research ≠ Visualization
Never expect strategic depth from a 1-line prompt inside a slide generator:
1. **Deep Research & Facts:** Run **Deep Research** (Gemini / ChatGPT) or upload verified PDFs/CSV datasets.
2. **Structured Storyline:** Prompt **Claude / ChatGPT** using *Outline + Context + Guardrails* (SCQA / Pyramid, 1 Action Title + 2–4 concise bullets per slide).
3. **Visual Rendering:** Send the approved outline to **Gamma**, **Microsoft Copilot**, **Napkin AI** (`.pptx`), **Kimi Slides** (Arabic RTL), **Canva Magic Design**, **PopAI**, or **Nano Banana 2**.

---

## Progressive Disclosure Reference
- [AI Presentation Workflows & Tool Comparison Matrix](./references/ai-deck-workflows.md) — Step-by-step workflows for Gamma, Claude, ChatGPT, Copilot, Canva Magic Design, Kimi Slides, PopAI, Napkin AI, Nano Banana 2, Julius AI, AnyGen, Word-to-PPT, and Arabic RTL recovery fixes.
- [Gamma-Style Visual Cards & Smart Diagrams](../../docs/guides/GAMMA_STYLE_DIAGRAMS.md) — Rebuild AI-exported slides as native editable rounded cards, KPI tiles, Bento grids, and RTL-mirrored vector diagrams.

---

## Quick AI Tool Selector
| Goal | Recommended Tool | Export Editability | Arabic RTL |
| :--- | :--- | :--- | :--- |
| Fastest styled pitch / card deck | **Gamma.app** (`Brief` density) | `.pptx` / `.pdf` (charts often static) | Excellent |
| Consulting storyline + Connectors / HTML | **Claude** (`Outline + Context + Guardrails`) | `.pptx` (template-aware) or `.html` | Excellent |
| Native M365 Docs/Data → Slides | **Microsoft Copilot** (`@PowerPoint` + `/file`) | Native `.pptx` (preserves Slide Master) | Good |
| In-app build/polish + live classroom quiz | **ChatGPT Add-in + AIPRM + ClassPoint** | Native editable `.pptx` shapes/text | Strong |
| Branded visual drafts & social decks | **Canva Magic Design** (`Magic Write`) | Canva / `.pptx` (verify fonts) | Strong |
| Free Arabic RTL editable deck | **Kimi Slides** (`Adaptive Mode` + `Embedded Fonts`) | Editable `.pptx` + transitions | **Native RTL** |
| Fast PDF/doc → slide summary cards | **PopAI** (document upload → outline) | Web / `.pptx` / `.pdf` | Good |
| Plain text → editable animated diagrams | **Napkin AI** (Spark icon → export **`.pptx`**) | **Editable native vector shapes** | Supported |
| Rough sketch → 2K isometric infographic | **Nano Banana 2** (2-pass empty-BG trick) | `16:9` `2K` PNG + native PPTX overlay | Visual check |
| Word document → deck in 1 click | **Word for the Web** (`Export to PowerPoint`) | Native `.pptx` | Good |
| Data-heavy research deck w/ live charts | **Julius AI** / **AnyGen** | Editable `.pptx` (+ source table export) | Good |

---

## Core Verification Checklist
- Review and edit the AI-generated **outline** *before* clicking Generate.
- Open every exported `.pptx` in desktop PowerPoint to verify fonts, Arabic RTL shaping, chart editability, and margins.
- Remove free-tier watermarks (e.g., Gamma `Slide menu > Edit Theme`) and replace generic or watermarked stock visuals.
- Re-audit Copilot auto-animations (Copilot animates elements one-by-one; regroup logically).

---

## ALWAYS DO / NEVER DO

### ALWAYS DO
- **ALWAYS** separate **Deep Research + Storylining** from **Visual Rendering**—feed real source documents instead of vague 2-word prompts.
- **ALWAYS** keep Gamma text density set to **`Brief`** during generation and expand only specific cards afterward.
- **ALWAYS** export **Napkin AI** diagrams as **`.pptx`** (never `.png`) when you want to edit or animate individual shapes sequentially.
- **ALWAYS** select **`Adaptive Mode`** and enable **`Embedded Fonts`** when exporting Arabic `.pptx` decks from **Kimi Slides**.
- **ALWAYS** instruct **Claude** inside PowerPoint to reuse an existing **Slide Master** layout—never generate from a blank unstyled slide.
- **ALWAYS** verify every AI-generated statistic, citation, chart axis, and Arabic glyph before executive delivery.

### NEVER DO
- **NEVER** try running Word's **`Export to PowerPoint`** feature in Desktop Word—it lives exclusively in **Word for the Web** (`office.com`).
- **NEVER** assume Gamma or Canva exported charts are natively editable inside PowerPoint's Chart Data Editor—use Julius AI, AnyGen, or native PowerPoint charts for finance decks.
- **NEVER** try animating a flat AI-generated infographic PNG directly without running the **2-pass empty background** removal step first.
- **NEVER** upload confidential enterprise or client records to consumer cloud AI tools without explicit data-governance approval.
- **NEVER** leave `Google Gemini Canvas` HTML outputs expected to act as native `.pptx` files—Canvas exports HTML only.

---

## Protocol & Verification Gate

Follow [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) for multilingual execution, 2-round intake (Fast-Track skip + Pre-Build Brief), and Anti-AI-Slop rules.

- **Intake focus:** Confirm (1) sources & confidentiality (bar consumer cloud tools for confidential data), (2) audience/slide count (`8–12` SCQA), (3) AI stack & editability, (4) Slide Master/palette/`Brief` density, (5) language/script/font embedding, (6) post-export finish (`.pptx`/PDF/quiz add-in).
- **Script routing:** RTL -> **Kimi Slides** (`Adaptive Mode` + `Embedded Fonts`) or Claude/Gamma -> Slide Master (`rtl="1"`); CJK/Indic/Cyrillic -> verify embedded fonts; never let raster AI draw dense non-Latin copy (use 2-pass empty-BG + native overlay).
- **Verify:** Approve outline before generating; inspect `.pptx` in desktop PowerPoint for Slide Master alignment, font embedding, chart editability, RTL/BiDi shaping, stripped free-tier watermarks, regrouped Copilot animations, and source-checked numbers/units. Handoff polish via [`powerpoint-studio-orchestrator`](../powerpoint-studio-orchestrator/SKILL.md).
