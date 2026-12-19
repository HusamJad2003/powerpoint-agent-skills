---
name: ppt-creative-typography-and-kinetic-text
description: >-
  Engineers broadcast-grade PowerPoint typography and kinetic text animations:
  masked text entrances, typewriter and Cyber Text (Swivel by letter), dual-direction
  neon glow titles, Arcade flicker fades, fill-plus-outline Glitch titles,
  multi-column kerning hacks, Split-Crop line reveals, pencil-scribble drawing
  animations, overlapped letter-by-letter hero covers, circular 3D globe text,
  and corporate/editorial font pairing systems. Use when designing hero title
  slides, motion-graphic text intros, or precision typography inside PowerPoint.
---

# PowerPoint Creative Typography & Kinetic Text

Turn flat text boxes into **motion-graphics-grade hero typography** directly inside Microsoft PowerPoint — zero After Effects required — while enforcing strict **script-safe animation rules** for LTR, RTL, CJK, and Indic decks.

## When to Use This Skill
- Building high-impact cover slides, section dividers, or motion-graphic intro titles.
- Animating **Typewriter**, **Cyber Text (`Swivel`)**, **Neon Glow**, **Arcade Flicker**, or **Glitch Fill+Outline** headlines.
- Creating **masked text entrances**, **Split-Crop line reveals**, or **overlapped letter-by-letter** covers.
- Faking precise **kerning/tracking** via the multi-column Text Box hack or wrapping **circular text** around a 3D globe.
- Choosing clean **display + body font pairings** and exact line/character spacing presets.

## Progressive Disclosure Reference
- [Kinetic Typography, Masks, Glow Titles & Kerning Recipes](./references/kinetic-text-and-typography-recipes.md) — Exact fonts, `pt` sizes, shadow blur/size percentages, `Bounce End` values, `Repeat` counts, Z-order masks, pencil-tip pivot grouping, and font-pairing matrix.

## Universal Language & Script Execution
- **Mirrors User Language:** Conduct discovery and build slide text natively in any language worldwide (LTR, RTL, CJK, Indic, BiDi).
- **CRITICAL — Cursive & Abugida Safety:**
  - **Arabic, Persian, Urdu (RTL cursive) & Indic / Thai abugidas:** **NEVER** apply `Animate text: By letter` or `Morph: Characters` (`byChar`) — PowerPoint splits connected glyphs and breaks ligatures/diacritics. Use **`By word`**, **`All at once`**, **Masked `Fly In`**, or **`Wipe` (`From Right` for RTL, `From Left` for LTR)** instead.
  - **Latin, Cyrillic, Greek (LTR non-cursive):** `By letter` (`0.03 s` Typewriter, `10%` delay `Swivel`) and `byChar` Morph are fully safe.
  - **CJK (Chinese, Japanese, Korean):** Populate `<a:ea>` font slots, use `1.35x–1.55x` line spacing on body copy, and avoid extreme `20 pt` character tracking on dense phrases.
- **Canonical UI Paths:** Always keep English Ribbon paths in backticks (`Font > Character Spacing`, `Effect Options > Animate text`) and note localized equivalents only if asked.

## Mandatory Interactive Discovery Interview (Ask Before Building)
Before designing a hero title or kinetic text sequence, ask these **5–6 compact questions** in the user's language:
1. **Text role & slide context:** Cover slide, section divider, video intro, quote callout, or CV/kinetic showcase? Share exact headline + subtitle copy. *(Default: 16:9 cover/divider slide)*
2. **Visual effect style:** Clean masked reveal, Split-Crop line reveal, Typewriter / Cyber `Swivel`, Neon Glow / Arcade Flicker, Glitch Fill+Outline, Overlapped Letters, Circular 3D text, or Scribble draw? *(Default: Split-Crop line reveal for corporate; Dual-direction Neon or Masked `Fly In` for showcase)*
3. **Typography & pairing:** Corporate brand fonts, or curated pairing (e.g., `Avenir Next` + `Darker Grotesque`, `Montserrat Black` + `ExtraLight`, `Raleway ExtraBold`, `League Spartan Black`)? *(Default: script-safe modern sans pairing)*
4. **Language, script & direction:** Target language and writing system (LTR / RTL / CJK / Indic / BiDi)? *(Default: match user prompt language; auto-lock safe animation mode)*
5. **Color palette & background:** Dark studio backdrop (`#000000` / `#0B1220`), light minimal canvas, or photo background? Exact accent hex? *(Default: high-contrast dark canvas for glow/neon; clean light canvas for corporate)*
6. **Timing & output:** Click-triggered live talk, auto-playing video intro (`After: 00:00.00`), or looping kiosk? Export `.pptx` only or also `.mp4`/`.gif`? *(Default: auto-play `0.5–1.5 s` crisp timing, `.pptx`)*

- **Fast-Track Rule:** If the user writes **`"use recommended defaults"`**, echo defaults in 4 lines and build immediately.
- **Pre-Build Confirmation Brief:** Confirm exact font, `pt` size, letter/line spacing, color/glow hex, mask Z-order, script-safe animation mode, and timing before building.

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

## Craft & Verification Gate
- **Anti-AI-Slop Standard:** Ban default `Calibri`/`Times New Roman` cover text, stretched aspect-ratio letters, `WordArt` heavy 3D bevels on body copy, thin script fonts during fast intro reveals, and visible borders on masking rectangles.
- **Post-Build Verification Checklist:**
  1. Spellcheck **before** running `Merge Shapes` or `Paste as Picture` (keep editable source text hidden in `Selection Pane`!).
  2. Verify zero `Shape Outline` leaks on background-matched mask rectangles.
  3. Confirm `Animate text: By letter` / `byChar` is **never** applied to cursive RTL or Indic/Thai runs.
  4. Verify `Start: With Previous` pairing on dual-layer (`fill` + `outline` or dual-direction neon) text layers so both move identically.
  5. Test playback with `Shift+F5` for flicker smoothness, letter spacing, and zero clipping at edges.
- **Multi-Skill Handoff:** Combine with cutout reveals via [`ppt-merge-shapes-and-image-masking`](../ppt-merge-shapes-and-image-masking/SKILL.md), video-in-text via [`ppt-multimedia-video-and-mp4-export`](../ppt-multimedia-video-and-mp4-export/SKILL.md), or full deck direction via [`powerpoint-studio-orchestrator`](../powerpoint-studio-orchestrator/SKILL.md).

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
