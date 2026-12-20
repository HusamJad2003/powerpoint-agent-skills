---
name: ppt-creative-typography-and-kinetic-text
description: >-
  Broadcast PowerPoint typography and kinetic text: masked entrances,
  typewriter/Cyber Swivel, dual-direction neon, Arcade flicker, Glitch fill+outline,
  Split-Crop reveals, overlapped covers, circular 3D text, font pairings.
---

# PowerPoint Creative Typography & Kinetic Text

Turn flat text boxes into **motion-graphics-grade hero typography** directly inside Microsoft PowerPoint — zero After Effects required — while enforcing strict **script-safe animation rules** for LTR, RTL, CJK, and Indic decks.

---

## When to Use This Skill
- Building high-impact cover slides, section dividers, or motion-graphic intro titles.
- Animating **Typewriter**, **Cyber Text (`Swivel`)**, **Neon Glow**, **Arcade Flicker**, or **Glitch Fill+Outline** headlines.
- Creating **masked text entrances**, **Split-Crop line reveals**, or **overlapped letter-by-letter** covers.
- Faking precise **kerning/tracking** via the multi-column Text Box hack or wrapping **circular text** around a 3D globe.
- Choosing clean **display + body font pairings** and exact line/character spacing presets.

---

## Progressive Disclosure Reference
- [Kinetic Typography, Masks, Glow Titles & Kerning Recipes](./references/kinetic-text-and-typography-recipes.md) — Exact fonts, `pt` sizes, shadow blur/size percentages, `Bounce End` values, `Repeat` counts, Z-order masks, pencil-tip pivot grouping, and font-pairing matrix.

---

## Quick Kinetic Typography Selector
| Effect | Font & Size Preset | Key Animation / Mechanic | Safe for RTL Cursive? |
| :--- | :--- | :--- | :---: |
| **Typewriter Text** | Sans or Mono, `36–72 pt` | `Appear` → `By letter`, **`0.03 s`** delay | **No** (use `By word` / `Wipe`) |
| **Cyber Text (`Swivel`)** | Bold geometric sans, `80–120 pt` | `Swivel` → `By letter`, **`10%` delay**, **`0.20 s`** | **No** (use `By word`) |
| **Neon Glow Dual-Direction** | `Raleway ExtraBold`, **`200 pt`** | Center Blue Shadow (`125%`, `40 pt` blur) + `Fly In` Top/Bottom, `2 s`, `Bounce End: 1.9 s`, `By letter` | **No** (use whole-word layers) |
| **Arcade Flicker Sign** | Bold uppercase sans, `140–200 pt` | `Fade` (`0.1 s`, **`Repeat: 12`**) *above* `Fly In`; shadow `100%`, `20 pt` blur | **Yes** (`All at once`) |
| **Glitch Fill + Outline** | Heavy display, `140–200 pt` | Top `text fill` (`From Top`) + Bottom `1.5 pt` white `text outline` (`From Bottom`) + `Cover (From Right)` | **Yes** (`All at once`) |
| **Masked Slide-Out Title** | `TW Cen MT` / `Century Gothic` `96 pt` | `No Outline` BG-matched mask + `Fly In` `0.5 s` (`Smooth End: 1.0 s`) or `Line` `0.75 s` | **Yes** |
| **Split-Crop Line Reveal** | `Avenir`, **`115 pt`** | `Paste as Picture` + `Crop` to center line + `Morph 1.0 s` + `Split` exit | **Yes** (paste keeps shaping!) |
| **Overlapped Hero Letters** | `League Spartan Black`, **`150 pt`** | 1 text box per letter + `Selection Pane` Z-order weave + soft shadow | **No** (breaks Arabic joins) |
| **Multi-Column Kerning** | Subtitle display, `18–32 pt` | `Text Box > Columns = letter count` + `Enter` per letter | **No** (LTR spaced subtitles only) |
| **Pencil Scribble Draw** | `Draw` tab freeform ink | `Wipe` / `Motion Path` + pencil grouped w/ invisible tip circle pivot | **Yes** |
| **Circular 3D Globe Text** | `Poppins ExtraBold` + `---` | `Text Effects > Transform > Circle`, equal W/H, rotate `90°` w/ Morph | **LTR only** |

---

## ALWAYS DO / NEVER DO

### ALWAYS DO
- **ALWAYS** keep hidden editable backup text boxes in **`Selection Pane`** (`Alt+F10`) whenever converting text to a picture (`Paste as Picture`) or vector (`Merge Shapes`).
- **ALWAYS** set **`0 cm`** internal text box margins (`Format Shape > Text Options > Text Box`) when aligning display headlines to strict layout grids.
- **ALWAYS** tighten oversized multi-line headings (`>= 96 pt`) using `Paragraph > Line Spacing > Multiple: 0.7–0.8`.
- **ALWAYS** use heavy geometric fonts (`Poppins`, `Montserrat Black`, `Arial Black`, `Impact`, `Raleway ExtraBold`) for rapid intro reveals and cutouts.
- **ALWAYS** use `Home > Font > Change Case` instead of retyping ALL CAPS headlines.

### NEVER DO
- **NEVER** apply `By letter` or `Morph: Characters` to Arabic, Persian, Urdu, or Indic/Thai cursive text.
- **NEVER** leave `Animate text: All at once` when targeting `Bounce End` on a single-letter Cyber/Neon effect.
- **NEVER** leave a thin border (`Shape Outline`) on a masking rectangle hiding kinetic text.
- **NEVER** apply heavy 3D `WordArt` effects to dense body paragraphs.
- **NEVER** use thin calligraphic script fonts for fast kinetic intro reveals (they become illegible mid-motion).

---

## Protocol & Verification Gate

Follow [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) for multilingual execution, 2-round intake (Fast-Track skip + Pre-Build Brief), and Anti-AI-Slop rules.

- **Intake focus:** Confirm (1) text role/copy, (2) effect (Masked, Split-Crop, Typewriter/Cyber `Swivel`, Neon, Arcade, Glitch, Overlapped, Circular 3D, Scribble), (3) font pairing, (4) language/script, (5) dark (`#000000`/`#0B1220`) vs. light canvas + accent HEX, (6) trigger/timing (`0.5–1.5 s`, `After: 00:00.00`) & `.pptx`/`.mp4`/`.gif`.
- **CRITICAL cursive/abugida guard:** **NEVER** apply `Animate text: By letter` or `Morph: Characters` (`byChar`) to Arabic/Persian/Urdu or Indic/Thai — use `By word`, `All at once`, Masked `Fly In`, or `Wipe` (`From Right` RTL / `From Left` LTR). Latin/Cyrillic/Greek allow `0.03 s` Typewriter & `10%` delay `Swivel`; CJK needs `<a:ea>` + `1.35–1.55×` line height (skip extreme `20 pt` tracking).
- **Verify:** Spellcheck *before* `Merge Shapes`/`Paste as Picture` (keep hidden editable backup in `Selection Pane`), zero mask `Shape Outline` leaks, `Start: With Previous` on dual layers, and `Shift+F5` playback check. Pair with [`ppt-merge-shapes-and-image-masking`](../ppt-merge-shapes-and-image-masking/SKILL.md), [`ppt-multimedia-video-and-mp4-export`](../ppt-multimedia-video-and-mp4-export/SKILL.md), or [`powerpoint-studio-orchestrator`](../powerpoint-studio-orchestrator/SKILL.md).
