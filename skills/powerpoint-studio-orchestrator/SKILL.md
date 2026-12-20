---
name: powerpoint-studio-orchestrator
description: Master PowerPoint creative brief, multilingual intake, and 25-skill router with Swarm support.
---

# PowerPoint Studio Orchestrator

Intake, creative direction, and routing hub for all **25 specialist PowerPoint skills** (`powerpoint-agent-skills`).

> **Protocols:** [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) · [`PORTABLE_SWARM_PROTOCOL.md`](../../docs/guides/PORTABLE_SWARM_PROTOCOL.md) · Mandatory manual: [`PowerPoint_Agent_Skills_Complete_Guide_EN.pdf`](../../docs/PowerPoint_Agent_Skills_Complete_Guide_EN.pdf)

## When to Use
- Requests spanning multiple domains, broad creative goals, or scratch-built decks needing unified look, motion, and script rules.
- Single-agent setups using **Mode B** sequential 5-role Swarm (`<150`-token handoffs).
- `-Lean` installs storing the 25 specialists inside `./specialists/`.

## Multi-Skill Route (1 → 25 Across 5 Domains)
- **D1 Core Design (9):** `color-theory-and-palettes` → `typography-and-font-pairing` → `layout-grids-and-visual-hierarchy` → `consulting-slides` → `slide-master` → `glassmorphism` → `data-charts` (+ `merge-shapes`, `ribbon-buttons`).
- **D2 Motion & Video:** `morph` → `simple-3d` → `motion-paths` → `parallax` → `3d-showcase-deck-generator` (+ `creative-typography`, `multimedia-video`).
- **D3 Interactive & Games:** `slide-zoom` → `interactive-quizzes` / `spinning-wheel-and-3d-games`.
- **D4 AI, Data & Code:** `excel-linked-charts` + `python-ooxml-vba` + `ai-presentation-pipelines` + `vba-macros-and-micro-interactions` *(v7.2 add-on #27)*.
- **D5 Delivery & Pitch:** `pitch-decks` → `presenter-delivery` + `mobile-tablet-and-web-decks`.

## Core Locks & Guards
- **2-round max intake** (or Fast-Track skip on `"use recommended defaults"`): lock palette HEX, fonts (`latin`/`ea`/`cs`), ratio, motion (`Entry→Move→Rotate→Return`), and deliverables once — never let specialists re-ask.
- **Craft floor:** `>= 30%` whitespace · `>= 2.0×` type scale · WCAG AA `>= 4.5:1` · zero dark-navy neon-box slop.
- **Script safety:** NEVER use `Morph: Characters` (`byChar`) on cursive RTL (Arabic/Persian/Urdu) or Indic/Thai scripts.
- **Verify:** OOXML ZIP/Morph + PNG inspection (`.pptx`), `< 3 MB` + frame deltas (`.gif`), intact RTL/BiDi shaping.

## References
- [master-creative-brief-interview.md](./references/master-creative-brief-interview.md) — 2-round intake bank, presets & full routing matrix.
- [global-language-typography-matrix.md](./references/global-language-typography-matrix.md) — LTR/RTL/CJK/Indic font slots & locale rules.
