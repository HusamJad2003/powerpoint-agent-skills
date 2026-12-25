---
name: ppt-consulting-slides-and-scqa
description: McKinsey/BCG/Bain PowerPoint SCQA, Pyramid Principle, MECE, Action Titles, bespoke visual proof, Gray+1-Accent.
---

# Consulting Slides, SCQA & Action Titles (`v9.0`)

McKinsey, BCG, and Bain narrative architecture using **SCQA/SCR**, **Minto Pyramid**, **MECE**, **Gray+1-Accent**, and **bespoke visual proof** tailored to every Action Title.

> **Protocol:** [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) · **Idea Bank (`30` mapped ideas):** `python scripts/pptx_toolkit/idea_bank.py --synthesize --skill ppt-consulting-slides-and-scqa`

## Zero-Template Mandate (`v9.0`)
Never clone `.pptx`/`.potx` templates, never call `scene_composer.py` presets, and never repeat a card/column skeleton across slides or projects. Every deck starts from a blank 16:9 canvas with Brand DNA tokens only, synthesizes bespoke A1–A6 primitives from the 830-idea bank (`idea_bank.py --synthesize`) into a validated `blueprint.json` (`blueprint_gate.py`), builds from scratch with `ooxml_primitives.py`, and must pass `anti_template_gate.py` + `office/validate.py --strict`.

## When to Use
- Turning raw findings into board decks, client proposals, or investor narratives (`8–12` slides, answer-first).
- Rewriting passive topic titles (`"Overview"`) into conclusion-first **Action Titles** (`"So What?"`).
- Selecting bespoke **A5 Data / Narrative Forms** per Action Title (SCQA Answer-First Chart, MECE Waterfall/Bridge, Direct-Label Trend, Before→After State Shift, Paradox Split, Evidence Dossier) instead of repeating 4-box SCQA cards.

## Core Rules & Guards
- **Action Titles:** Strictly **1–2 crisp lines** (`~14` words avg) stating the conclusion across all scripts (account for DE/FR `+20–30%` expansion).
- **Bespoke Visual Proof per Claim:** Each Action Title dictates its own **unswappable** visual evidence (e.g., bridge chart for margin decomposition, asymmetric split for strategic trade-off, annotated scatter for prioritization) — never force unrelated arguments into identical boxed pillars.
- **Gray + 1 Accent:** Neutral slate/gray context + **1 focal brand accent** only; thin aligned source footers (`9–10 pt`).
- **RTL flow:** Mirror Column 1, timelines, SCQA progression, and arrows right→left; match formal boardroom register and locale units/dates.
- **Verify:** Read titles 1→N alone (**Horizontal Flow**), confirm bespoke visuals prove each title (**Vertical Flow**), zero overlapping/missing pillars (**MECE**), plus `blueprint_gate.py` + `anti_template_gate.py`.

## Full Reference
- [scqa-pyramid-action-titles.md](./references/scqa-pyramid-action-titles.md) — 5-step workflow, bespoke SCQA/MECE visual forms, narrative audits & archived skill guide.
