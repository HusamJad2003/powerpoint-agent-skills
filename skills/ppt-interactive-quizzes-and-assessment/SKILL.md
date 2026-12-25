---
name: ppt-interactive-quizzes-and-assessment
description: Interactive PowerPoint quizzes, Triggers, hidden feedback, scorecards, ClassPoint, branching.
---

# Interactive Quizzes & Assessment

Bespoke self-paced native **Trigger quizzes**, Hidden Feedback slides, diagnostic scorecards, silhouette games, **ClassPoint** polls, and Canva branching authored from scratch on a blank 16:9 canvas.

> **Protocol:** [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md)
> **Zero-Template Mandate (`v9.0`):** Never clone `.pptx`/`.potx` templates, never call `scene_composer.py` presets, and never repeat a card/column skeleton across slides or projects. Every deck starts from a blank 16:9 canvas with Brand DNA tokens only, synthesizes bespoke A1–A6 primitives from the 830-idea bank (`idea_bank.py --synthesize`) into a validated `blueprint.json` (`blueprint_gate.py`), builds from scratch with `ooxml_primitives.py`, and must pass `anti_template_gate.py` + `office/validate.py --strict`.

## Bespoke Interactive Trigger & Quiz Synthesis (23 Bank Ideas)
- **Zero Classroom Templates or External Game Packs:** Never download, clone, or swap copy inside external "Classroom Templates" or free `.pptx` quiz packs. Build every question stage, trigger graph, feedback state, and scorecard from scratch with Brand DNA tokens and `scripts/pptx_toolkit/ooxml_primitives.py`.
- **Idea Bank Link (`23` mapped ideas):** Synthesize bespoke assessment mechanics from `data/powerpoint_ideas_bank.json` via `python scripts/pptx_toolkit/idea_bank.py --synthesize --topic "<topic>" --slides N` (maps to **A3 Motion & OOXML Mechanic**: `On-Click Trigger Drawer/Quiz`, `Slide-Zoom Hub`, and bespoke **A1/A2** interactive stages).

## When to Use
- Bespoke e-learning checks (`5–10` Qs, `4` options), mastery-gated `Next` buttons, or PDF-safe `Last Slide Viewed` feedback loops.
- 2-slide Game-Show Hexagon reveals, silhouette click-to-reveal guessing games, or live audience leaderboards (ClassPoint = Windows Desktop only).

## Core Rules & Guards
- **Accessibility:** Pair **color + icon/label** (never color-only green/red); WCAG `>= 4.5:1`; disable `Advance Slide > On Mouse Click`.
- **Feedback safety:** Mark feedback slides **`Hide Slide`** so linear stepping never leaks answers; stack animations via **`Animations > Add Animation`**.
- **RTL & IDs:** Mirror answer grids right→left, place `Next` bottom-left, keep `Selection Pane` IDs ASCII (`Wrong_A`, `Correct_B`, `Btn_Next`, `Rate_1..5`), `20–35%` expansion, zero `byChar` on cursive titles.
- **Verify:** `Shift+F5` empty clicks, repeated wrong clicks, `Try Again`/`Last Slide Viewed` loops, `Next` hidden until right, silhouette toggles on 2 items.

## Full Reference
- [triggers-and-assessment-systems.md](./references/triggers-and-assessment-systems.md) — Trigger patterns, scorecards, ClassPoint notes & archived skill guide.
