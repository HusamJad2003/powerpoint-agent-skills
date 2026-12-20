---
name: ppt-merge-shapes-and-image-masking
description: >-
  PowerPoint Merge Shapes (Union, Combine, Fragment, Intersect, Subtract), Text
  Masking cutouts, multi-shape photo fills, Slide Master picture placeholders, Edit
  Points, Remove Background, and Crop to Shape.
---

# PowerPoint Merge Shapes & Image Masking

Create Photoshop-grade photo cutouts, magazine-cover text masks, and reusable custom-shaped picture placeholders natively using **`Shape Format > Merge Shapes`** and **`Picture Format`**.

---

## When to Use This Skill
- Punching transparent letters out of a solid overlay (**Text Masking**) to reveal a background photo or sweeping visual.
- Filling multiple geometric shapes (hexagons, rounded columns, diagonal slices) with **one unified seamless photograph**.
- Building **one-click custom-shaped Picture Placeholders** inside Slide Master (no manual cropping for teammates!).
- Designing **3D folded ribbons**, **half-circles**, **cut-away badges**, or **curved wave overlays** (`Edit Points`).
- Isolating foreground subjects via **`Remove Background`** or creating **overlapped letter-by-letter** title posters.

---

## Reference Guide
- [Merge Shapes, Text Masking & Custom Placeholders Playbook](./references/merge-shapes-and-masking-recipes.md) — Exact selection-order rules for all 5 boolean operators (`Union`, `Combine`, `Fragment`, `Intersect`, `Subtract`), Text Masking, Unified Photo Fill (`Clipboard` + `Tile` offset), Slide Master Custom Picture Placeholders, Overlapped Letters, and Background Removal recipes with expected visual results.

---

## Golden Rule: Selection Order Controls the Result
In **`Shape Format > Merge Shapes`** (Desktop PowerPoint, 2+ objects selected with `Shift`/`Ctrl`):
- **`Union`:** Fuses shapes → inherits fill/outline of **1st** selected object.
- **`Combine`:** Fuses shapes & **punches out overlap** → select **rectangle FIRST, text SECOND** for Text Masking!
- **`Fragment`:** Slices every crossing path into independent editable pieces.
- **`Intersect`:** Keeps **only overlap** → select **Picture Placeholder FIRST, custom shape SECOND** to preserve placeholder behavior!
- **`Subtract`:** Cuts 2nd shape out of 1st → select **base shape FIRST, cutter SECOND**!

---

## Core Recipes Quick Table
| Goal | Click Path | Critical Order | Expected Visual Result |
| :--- | :--- | :--- | :--- |
| Cutout text window | `Merge Shapes > Combine / Subtract` | Shape **1st**, Text **2nd** | Photo shows cleanly inside hollow letters |
| Unified multi-shape photo | `Union` → `Format Shape > Fill > Picture > Clipboard` | Select all shapes | One continuous image spans separate panels |
| Reusable shaped image slot | `Slide Master > Insert Placeholder > Picture` → `Intersect` | Placeholder **1st**, Shape **2nd** | One-click auto-cropped hexagon/grid photo |
| Curved wave divider | `Right-click Shape > Edit Points` | Drag white Bezier handles | Smooth organic wave frame over full-bleed photo |
| Quick single photo crop | `Picture Format > Crop > Crop to Shape` | 1 image selected | Crisp circle/hexagon/arrow photo cutout |
| Subject cutout layer | `Picture Format > Remove Background > Keep Changes` | Mark Keep/Remove zones | Foreground isolated for layered text-behind effects |

---

## ALWAYS DO / NEVER DO

### ALWAYS DO
- **ALWAYS** spellcheck and finalize text *before* running `Merge Shapes > Combine / Subtract` (merging converts text into permanent vector paths).
- **ALWAYS** double-check **selection order** (`1st object = surviving host properties`).
- **ALWAYS** set `Shape Outline > No Outline` after merging unless creating intentional stroked frames.
- **ALWAYS** refine framing after dropping a photo into a custom shape via `Picture Format > Crop`.

### NEVER DO
- **NEVER** select the text box *before* the overlay rectangle when subtracting/combining a Text Mask (destroys the overlay!).
- **NEVER** select the custom vector shape *before* the `Picture Placeholder` in Slide Master when clicking `Intersect` (loses one-click placeholder behavior!).
- **NEVER** expect `Merge Shapes` in PowerPoint for the Web—boolean merging is a **Desktop PowerPoint** feature.
- **NEVER** leave visible outline borders around `Tile picture as texture` seams when building unified multi-panel masks.

---

## Protocol & Verification Gate

Follow [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) for multilingual execution, 2-round intake (Fast-Track skip + Pre-Build Brief), and Anti-AI-Slop rules.

- **Intake focus:** Confirm (1) effect (Text Mask, mosaic/hex/diagonal grid, Slide Master Picture Placeholder, wave divider, `Remove Background` cutout), (2) word(s)/photo ratio & Desktop availability (`Merge Shapes` is Desktop-only), (3) overlay HEX + `No Outline`/hairline rim, (4) language/heavy geometric font, (5) static vs. reusable Master vs. Morph (`Objects` only), (6) UI recipe vs. OOXML/SVG spec.
- **Script-safe masking:** Keep hidden editable text backup (`Eye` off) before merging; never break cursive RTL ligatures with spaces/tracking; use clean heavy Gothic/sans for CJK counters; keep Indic/diacritic marks inside the frame before subtracting; mirror diagonal slices/waves right→left for RTL.
- **Verify:** Selection order (`Shape 1st -> Text 2nd` cutouts; `Placeholder 1st -> Shape 2nd` Master masks), spellcheck + ligatures verified pre-merge, zero stray outlines/seams/stretched ratios, high contrast, tested full-screen. Route via [`powerpoint-studio-orchestrator`](../powerpoint-studio-orchestrator/SKILL.md).
