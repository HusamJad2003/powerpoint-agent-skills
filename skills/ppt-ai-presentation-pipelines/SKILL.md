---
name: ppt-ai-presentation-pipelines
description: >-
  Orchestrates end-to-end AI presentation workflows separating deep research and
  structured storylining from visual rendering. Covers the 3-step Deep Research
  + LLM + Gamma pipeline, Microsoft Copilot (@PowerPoint, Custom Skills, Design
  Ideas, interactive slides), ChatGPT (PowerPoint Add-in, Canva Connector,
  ClassPoint, AIPRM), Claude (Connectors, HTML Slides, .md style guides), Canva
  Magic Design, Kimi Slides (Arabic RTL), PopAI, Napkin AI editable .pptx
  diagrams, Nano Banana 2 2K infographics, and Word-for-the-Web 1-click export.
  Use when choosing AI slide tools, building Arabic or English decks rapidly, or
  turning raw notes and sketches into editable PowerPoint slides.
---

# PowerPoint AI Presentation Pipelines

Combine **grounded research & consulting storylining** with the right **AI visualization engine** so decks look agency-grade while staying accurate, editable, and **Arabic RTL-ready**.

## Golden Rule: Research ≠ Visualization
Never expect strategic depth from a 1-line prompt inside a slide generator:
1. **Deep Research & Facts:** Run **Deep Research** (Gemini / ChatGPT) or upload verified PDFs/Excel files.
2. **Structured Storyline:** Prompt **Claude / ChatGPT** using *Outline + Context + Guardrails* (SCQA / Pyramid, 1 Action Title + 2–4 concise bullets per slide).
3. **Visual Rendering:** Send the approved outline to **Gamma**, **Microsoft Copilot**, **Napkin AI** (`.pptx`), **Kimi Slides** (Arabic RTL), **Canva Magic Design**, **PopAI**, or **Nano Banana 2**.

## Progressive Disclosure Reference
- [AI Presentation Workflows & Tool Comparison Matrix](./references/ai-deck-workflows.md) — Step-by-step EN + AR workflows for Gamma, Claude, ChatGPT, Copilot, Canva Magic Design, Kimi Slides, PopAI, Napkin AI, Nano Banana 2, Julius AI, AnyGen, Word-to-PPT, and Arabic RTL recovery fixes.

## Quick AI Tool Selector
| Goal | Recommended Tool | Export Editability | Arabic RTL |
| :--- | :--- | :--- | :--- |
| Fastest styled pitch / card deck | **Gamma.app** (`Brief` density) | `.pptx` / `.pdf` (charts often static) | Excellent |
| Consulting storyline + Connectors / HTML | **Claude** (`Outline + Context + Guardrails`) | `.pptx` (template-aware) or `.html` | Excellent |
| Native M365 Excel/Word → Slides | **Microsoft Copilot** (`@PowerPoint` + `/file`) | Native `.pptx` (preserves Slide Master) | Good |
| In-app build/polish + live classroom quiz | **ChatGPT Add-in + AIPRM + ClassPoint** | Native editable `.pptx` shapes/text | Strong |
| Branded visual drafts & social decks | **Canva Magic Design** (`Magic Write`) | Canva / `.pptx` (verify fonts) | Strong |
| Free Arabic RTL editable deck | **Kimi Slides** (`Adaptive Mode` + `Embedded Fonts`) | Editable `.pptx` + transitions | **Native RTL** |
| Fast PDF/doc → slide summary cards | **PopAI** (document upload → outline) | Web / `.pptx` / `.pdf` | Good |
| Plain text → editable animated diagrams | **Napkin AI** (Spark icon → export **`.pptx`**) | **Editable native vector shapes** | Supported |
| Rough sketch → 2K isometric infographic | **Nano Banana 2** (2-pass empty-BG trick) | `16:9` `2K` PNG + native PPTX overlay | Visual check |
| Word document → deck in 1 click | **Word for the Web** (`Export to PowerPoint`) | Native `.pptx` | Good |
| Data-heavy research deck w/ live charts | **Julius AI** / **AnyGen** | Editable `.pptx` (+ Excel source list) | Good |

## Core Verification Checklist
- Review and edit the AI-generated **outline** *before* clicking Generate.
- Open every exported `.pptx` in desktop PowerPoint to verify fonts, Arabic RTL shaping, chart editability, and margins.
- Remove free-tier watermarks (e.g., Gamma `Slide menu > Edit Theme`) and replace generic or watermarked stock visuals.
- Re-audit Copilot auto-animations (Copilot animates elements one-by-one; regroup logically).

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
- **NEVER** assume Gamma or Canva exported charts are natively Excel-editable inside `.pptx`—use Julius AI, AnyGen, or native PowerPoint charts for finance decks.
- **NEVER** try animating a flat AI-generated infographic PNG directly without running the **2-pass empty background** removal step first.
- **NEVER** upload confidential enterprise or client records to consumer cloud AI tools without explicit data-governance approval.
- **NEVER** leave `Google Gemini Canvas` HTML outputs expected to act as native `.pptx` files—Canvas exports HTML only.
