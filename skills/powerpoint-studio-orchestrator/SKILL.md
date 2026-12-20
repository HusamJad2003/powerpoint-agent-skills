---
name: powerpoint-studio-orchestrator
description: >-
  Master Creative Brief, multilingual intake, and 22-skill router for PowerPoint
  Agent Skills. Locks palette, typography, LTR/RTL/CJK/BiDi rules, motion, 3D,
  interactivity, and deliverables before routing specialists.
---

# PowerPoint Studio Orchestrator

The flagship **intake, creative direction, and routing hub** for all **22 granular specialist PowerPoint skills** in **PowerPoint Agent Skills** (`powerpoint-agent-skills`).

Use this skill first whenever a request spans **multiple PowerPoint skills**, starts with a **broad or vague creative goal**, requires **unified visual + motion + language direction**, or needs an executive deck, 3D Morph showcase, interactive hub, or automated `.pptx` pipeline engineered from scratch.

> Grounded in [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) and the [`23-Skill Architecture Matrix`](../../docs/guides/SKILLS_ARCHITECTURE_MATRIX.md).
> **Portable Swarm Mode:** Works with or without native `/swarm` via [`PORTABLE_SWARM_PROTOCOL.md`](../../docs/guides/PORTABLE_SWARM_PROTOCOL.md) (Mode A parallel / Mode B 5-role sequential pipeline).
> **Mandatory Manual:** Always keep [`PowerPoint_Agent_Skills_Complete_Guide_EN.pdf`](../../docs/PowerPoint_Agent_Skills_Complete_Guide_EN.pdf) bundled beside installed skills.

---

## Included References

| File | Purpose |
| --- | --- |
| [master-creative-brief-interview.md](./references/master-creative-brief-interview.md) | Full 2-round agency intake bank, motion/3D choreography spec sheet, aesthetic presets, and Pre-Build Confirmation Brief template |
| [global-language-typography-matrix.md](./references/global-language-typography-matrix.md) | Global writing-system matrix (LTR, RTL Arabic/Hebrew/Persian/Urdu, CJK, Indic/Thai), OOXML `<a:latin>`/`<a:ea>`/`<a:cs>` font slots, BiDi rules, and locale formatting |

---

## Multi-Skill Routing Matrix (1 Orchestrator → 22 Specialists Across 5 Domains)

| Domain | Deliverable Archetype | Primary Specialist Sequence |
| --- | --- | --- |
| **1. Core Design & Craft** | Executive / Board Presentation | `ppt-consulting-slides-and-scqa` → `ppt-slide-master-and-brand-themes` → `ppt-glassmorphism-neumorphism-and-lighting` → `ppt-data-charts-and-infographics` |
| **1. Core Design & Craft** | Custom Cutouts & UI Click-Paths | `ppt-merge-shapes-and-image-masking` + `ppt-ribbon-buttons-and-shortcuts` |
| **2. 3D Motion, Typography & Multimedia** | Live Morph & 3D Showcase | `ppt-morph-transition-mastery` → `ppt-simple-3d-motion-graphics` → `ppt-motion-paths-and-looping-animations` → `ppt-parallax-and-infinite-zoom` → `ppt-3d-showcase-deck-generator` |
| **2. 3D Motion, Typography & Multimedia** | Kinetic Titles, Video-in-Text & MP4 | `ppt-creative-typography-and-kinetic-text` + `ppt-multimedia-video-and-mp4-export` |
| **3. Interactive Decks & Games** | Interactive Hub, Quiz or Game | `ppt-slide-zoom-and-website-navigation` → `ppt-interactive-quizzes-and-assessment` and/or `ppt-spinning-wheel-and-3d-games` |
| **4. AI, Linked Data & Code Automation** | Programmatic, Linked Charts & AI Deck | `ppt-excel-linked-charts-and-batch-decks` + `ppt-python-ooxml-and-vba-automation` + `ppt-ai-presentation-pipelines` (+ `ppt-ribbon-buttons-and-shortcuts` for manual desktop polish) |
| **5. Delivery, Strategy Decks & Mobile** | Pitch Deck, Company Profile, Live Talk & Mobile | `ppt-pitch-decks-and-company-profiles` → `ppt-presenter-delivery-and-speaker-notes` + `ppt-mobile-tablet-and-web-decks` |

> **Full 22-Skill Rule:** Pass the confirmed brief verbatim to each routed skill and instruct it to skip duplicate intake questions while still enforcing its domain Craft & Verification Gate.


---

## Protocol & Verification Gate

Follow [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) for any-language execution (LTR/RTL/CJK/Indic/BiDi, canonical English syntax), 2-round intake (Fast-Track skip + Pre-Build Brief), and Anti-AI-Slop standards.

- **Intake focus (use [master-creative-brief-interview.md](./references/master-creative-brief-interview.md)):** Round 1 covers (1) goal/audience/type, (2) language/locale/fiscal year, (3) named aesthetic (`#ECEFF1` Neumorphism, Glassmorphism, Swiss, Warm Minimal, Color-Wash, Gray+1-Accent, Dark Obsidian), (4) brand hexes/fonts (`WCAG AA >= 4.5:1`), (5) ratio/motion (`byObject`, `.glb`, Entry→Move→Rotate→Return), (6) interactivity/charts/outputs (`.pptx`, `.potx`, `.gif`, `.png`, `.pdf`); Round 2 max 3 follow-ups.
- **Orchestration lock:** Emit one Creative & Technical Brief and pass it verbatim downstream so specialists never re-ask answered questions; never mix disconnected slide styles or apply `byChar` Morph to cursive/Indic/Thai scripts.
- **Verify:** OOXML ZIP/Morph check + PNG inspection (`.pptx`), frame deltas + `< 3 MB` (`.gif`), Slide Master inheritance, native chart datasheets, and intact RTL/CJK/Indic shaping + BiDi order.
