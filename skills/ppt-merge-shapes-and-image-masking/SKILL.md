---
name: ppt-merge-shapes-and-image-masking
description: >-
  Masters PowerPoint boolean shape operations (Merge Shapes: Union, Combine,
  Fragment, Intersect, Subtract), Text Masking cutouts, unified multi-shape
  photo fills, custom-shaped Slide Master picture placeholders, Edit Points
  bezier curves, Remove Background foreground splits, Crop to Shape, and
  overlapped hero typography. Use when designing custom vector silhouettes,
  magazine-style cutout cover slides, hexagonal photo grids, or custom image
  masks directly inside PowerPoint without Photoshop or Illustrator.
---

# PowerPoint Merge Shapes & Image Masking

Create Photoshop-grade photo cutouts, magazine-cover text masks, and reusable custom-shaped picture placeholders natively using **`Shape Format > Merge Shapes | تنسيق الشكل > دمج الأشكال`** and **`Picture Format | تنسيق الصورة`**.

## When to Use This Skill
- Punching transparent letters out of a solid overlay (**Text Masking**) to reveal a background photo or sweeping visual.
- Filling multiple geometric shapes (hexagons, rounded columns, diagonal slices) with **one unified seamless photograph**.
- Building **one-click custom-shaped Picture Placeholders** inside Slide Master (no manual cropping for teammates!).
- Designing **3D folded ribbons**, **half-circles**, **cut-away badges**, or **curved wave overlays** (`Edit Points`).
- Isolating foreground subjects via **`Remove Background`** or creating **overlapped letter-by-letter** title posters.

## Reference Guide
- [Merge Shapes, Text Masking & Custom Placeholders Playbook](./references/merge-shapes-and-masking-recipes.md) — Exact selection-order rules for all 5 boolean operators (`Union`, `Combine`, `Fragment`, `Intersect`, `Subtract`), Text Masking, Unified Photo Fill (`Clipboard` + `Tile` offset), Slide Master Custom Picture Placeholders, Overlapped Letters, and Background Removal recipes with expected visual results.

## Golden Rule: Selection Order Controls the Result
In **`Shape Format > Merge Shapes | تنسيق الشكل > دمج الأشكال`** (Desktop PowerPoint, 2+ objects selected with `Shift`/`Ctrl`):
- **`Union | اتحاد`:** Fuses shapes → inherits fill/outline of **1st** selected object.
- **`Combine | ضم`:** Fuses shapes & **punches out overlap** → select **rectangle FIRST, text SECOND** for Text Masking!
- **`Fragment | تجزئة`:** Slices every crossing path into independent editable pieces.
- **`Intersect | تقاطع`:** Keeps **only overlap** → select **Picture Placeholder FIRST, custom shape SECOND** to preserve placeholder behavior!
- **`Subtract | طرح`:** Cuts 2nd shape out of 1st → select **base shape FIRST, cutter SECOND**!

## Core Recipes Quick Table
| Goal | Click Path | Critical Order | Expected Visual Result |
| :--- | :--- | :--- | :--- |
| Cutout text window | `Merge Shapes > Combine / Subtract` | Shape **1st**, Text **2nd** | Photo shows cleanly inside hollow letters |
| Unified multi-shape photo | `Union` → `Format Shape > Fill > Picture > Clipboard` | Select all shapes | One continuous image spans separate panels |
| Reusable shaped image slot | `Slide Master > Insert Placeholder > Picture` → `Intersect` | Placeholder **1st**, Shape **2nd** | One-click auto-cropped hexagon/grid photo |
| Curved wave divider | `Right-click Shape > Edit Points` | Drag white Bezier handles | Smooth organic wave frame over full-bleed photo |
| Quick single photo crop | `Picture Format > Crop > Crop to Shape` | 1 image selected | Crisp circle/hexagon/arrow photo cutout |
| Subject cutout layer | `Picture Format > Remove Background > Keep Changes` | Mark Keep/Remove zones | Foreground isolated for layered text-behind effects |

## ALWAYS DO / NEVER DO

### ALWAYS DO
- **ALWAYS** spellcheck and finalize text *before* running `Merge Shapes > Combine / Subtract` (merging converts text into permanent vector paths).
- **ALWAYS** double-check **selection order** (`1st object = surviving host properties`).
- **ALWAYS** set `Shape Outline > No Outline` after merging unless creating intentional stroked frames.
- **ALWAYS** refine framing after dropping a photo into a custom shape via `Picture Format > Crop | تنسيق الصورة > قص`.

### NEVER DO
- **NEVER** select the text box *before* the overlay rectangle when subtracting/combining a Text Mask (destroys the overlay!).
- **NEVER** select the custom vector shape *before* the `Picture Placeholder` in Slide Master when clicking `Intersect` (loses one-click placeholder behavior!).
- **NEVER** expect `Merge Shapes` in PowerPoint for the Web—boolean merging is a **Desktop PowerPoint** feature.
- **NEVER** leave visible outline borders around `Tile picture as texture` seams when building unified multi-panel masks.
