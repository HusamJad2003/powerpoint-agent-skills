# Kinetic Typography, Masks, Glow Titles & Font Pairing Recipes

> Exact numeric specifications, official English Microsoft 365 PowerPoint click paths, Z-order layers, and script-safe fallbacks.

---

## 1. Typography Foundations & Precision Spacing Controls

### Typeface vs. Font & Hierarchy Basics
- **Typeface** = design family (`Serif`/Roman, `Sans-Serif`, `Slab`, `Script`); **Font** = specific weight/size/style combination inside that family.
- **Historical Context:** Early presses copied dense calligraphy (poor legibility, high ink). In **1470**, Nicolas Jenson created the first Roman Serif typeface by removing heavy flourishes while preserving small corner strokes (`serifs`).
- **Font Tone Matching:** Match font personality to deck energy — corporate precision (`Sans-Serif`), heritage editorial (`Serif`), kinetic showcase (`Heavy Geometric Sans`).

### Exact Spacing & Reset Commands
| Control | Ribbon Path | Recommended Value | Visual Result |
| :--- | :--- | :--- | :--- |
| **Subtle Tracking** | `Home > Font > Character Spacing > Expanded` | **`+1 pt`** | Crisp modern polish on headings |
| **Minimalist Subtitle** | `Home > Font > Character Spacing > Very Loose` | **`20 pt` expanded** | Wide luxury/editorial subtitle (`Engravers MT`, uppercase white) |
| **Oversized Title Line Height** | `Home > Paragraph > Line Spacing > Multiple` | **`0.7–0.8`** (`96 pt+`) | Prevents massive line gaps on stacked hero titles |
| **Zero-Bleed Alignment** | `Format Shape > Text Options > Text Box` | **All margins = `0 cm`** | Text hugs guide lines pixel-for-pixel |
| **Case Switch (No Retype)** | `Home > Font > Change Case` | `UPPERCASE` / `Title Case` / `Toggle` | Converts casing cleanly without breaking styling |
| **Strip Inline Formatting** | `Home > Slides > Reset` | 1 click | Restores Slide Master placeholder defaults |

### Curated Tutorial Font Pairings (LTR)
| Vibe / Deck Type | Display / Heading Font | Body / Companion Font |
| :--- | :--- | :--- |
| **Corporate / Consulting** | `Arial Bold`, `Bahnschrift`, `Franklin Gothic Medium Condensed` | `Arial`, `Segoe UI`, `Aptos` |
| **Modern Editorial / Tech** | `Avenir Next`, `Space Grotesk`, `Darker Grotesque`, `Century Gothic` | `Inter`, `Segoe UI`, `Avenir` |
| **Bold Poster + Script Accent** | `Bebas` / `Babas Noir` / `Montserrat Black` | `SignPainter` / `Freestyle Script` (sparingly) |
| **Oversized Cutout / Intro** | `Impact`, `Poppins ExtraBold` (`80–88 pt`), `Arial Black`, `Futura Extra Black Condensed` (`260 pt`) | `Montserrat ExtraLight` / `TW Cen MT` |
| **High-Impact Display** | `Kirvy` / `Kira Maru` (`96 pt`), `Hanson` (`190 pt / 125 pt`), `Engravers MT` (`20 pt` tracking) | `Century Gothic` / `TW Cen MT` |
| **Arabic / RTL Modern** | `IBM Plex Sans Arabic Bold`, `Cairo Bold`, `Dubai Bold` | `Segoe UI`, `Dubai`, `Noto Naskh Arabic` |

*(For CJK, Cyrillic, Greek, Indic, and Hebrew font slots, see [`global-language-typography-matrix.md`](../../powerpoint-studio-orchestrator/references/global-language-typography-matrix.md).)*

---

## 2. Dynamic Animated Titles (Neon, Arcade Flicker & Glitch)

> **Canvas Setup:** `Blank` layout, solid `#000000` (or `#090D16`) background, centered alignment (`Shape Format > Align > Align Center` + `Align Middle`).

### Recipe A: Dual-Direction `NEON` Glow Title
1. Type `NEON` in **`Raleway ExtraBold`**, **`200 pt`**, **White (`#FFFFFF`)**.
2. Open **`Format Shape > Text Options > Text Effects > Shadow`**:
   - Preset: **Center** (`Outer > Offset: Center`)
   - Color: vivid **Neon Blue** (`#00D4FF` or `#2563EB`)
   - **`Size: 125%`** | **`Blur: 40 pt`** | `Transparency: 0%`
3. Apply **`Animations > Fly In`**: `From Top`, `Duration: 2.00 s`, `Effect Options > Smooth End`, **`Bounce End: 1.90 s`**, **`Animate text: By letter`**.
4. Duplicate the text box (`Ctrl+Shift+Drag` or `Ctrl+D`), align dead-on top (`Align Center`, `Align Middle`), change its `Fly In` to **`From Bottom`**, and set **`Start: With Previous`**.
- **Expected Result:** Letters drop from above and rise from below in a glowing elastic snap that locks cleanly together.

### Recipe B: `ARCADE` Neon Flicker Sign
1. Type `ARCADE` in bold uppercase (`160–200 pt`), coloring **each letter** with a sampled neon accent via **Eyedropper**.
2. Apply `Text Options > Shadow`: Center preset, matching letter color or glow hue, **`Size: 100%`**, **`Blur: 20 pt`**.
3. Apply **`Animations > Entrance > Fly In`** (`0.50–1.00 s`).
4. Click **`Add Animation > Entrance > Fade`**, drag it **above** `Fly In` in `Animation Pane`, set **`Duration: 0.10 s`**, and **`Timing > Repeat: 12`**.
- **Expected Result:** Simulates a physical neon marquee tube sputtering on before settling cleanly.

### Recipe C: `GLITCH` Layered Fill + Outline Title
1. Type `GLITCH` (`160–200 pt`, heavy display font, White). Rename **`text fill`** in `Selection Pane` (`Alt+F10`).
2. Duplicate directly in place (`Ctrl+D`, align Center/Middle) and rename **`text outline`**.
3. On `text outline`: set **`Text Fill: No Fill`**, **`Text Outline: Solid line, White, 1.5 pt`**.
4. Keep **`text fill`** **on top** in `Selection Pane` (`Bring to Front`).
5. Animate both with **`Start: With Previous`**: `text fill` → `Fly In (From Top)`, `text outline` → `Fly In (From Bottom)`.
6. Apply **`Transitions > Cover (From Right)`** onto the slide.
- **Expected Result:** Solid and hollow wireframe typographic layers slice apart and lock together seamlessly.

---

## 3. Typewriter & Cyber Text (`Swivel` By Letter)

- **Classic Typewriter (LTR non-cursive only):**
  1. Apply `Animations > Entrance > Appear`.
  2. Double-click inside `Animation Pane` → `Effect Options > Animate text: By letter` → **`0.03 s` delay between letters**.
- **Futuristic Cyber Text (`Swivel`):**
  1. Title: `Animations > Add Animation > More Entrance Effects > Swivel`.
  2. `Effect Options > Animate text: By letter` (**`10%` delay**), **`Duration: 0.20 s`**, **`Start: With Previous`**.
  3. Copy to body copy with **`Animation Painter`** (`Alt+Shift+C`), then switch body text to **`Animate text: By word`** (`Start: After Previous`).
- **RTL / Arabic Safe Alternative:** Use **`Wipe` (`From Right`)** or **`By word`** `Fade` (`0.15 s` delay) + `0.5 s` cursor blink shape (`Appear`/`Disappear` repeat) so cursive ligatures stay intact.

---

## 4. Masked Slide-Out Text & Motion-Graphic Typography

```text
[Layer 3 — Front]  Invisible Mask Rectangle (Fill = EXACT Slide BG, No Outline!)
[Layer 2 — Mid]    Headline / Callout Text Box (TW Cen MT 96 pt Bold Italic or Century Gothic)
[Layer 1 — Back]   Slide Background (Solid Color or Cropped Photo Match)
```
1. Place text box at its final readable spot, optionally paired with thin accent lines (`Wipe` `0.25 s`, `From Right / Top / Left`).
2. Draw a `No Outline` rectangle covering the travel origin (exact slide BG color — or cropped duplicate of a photo background aligned `Top/Left`).
3. Put the mask **in front of** the hidden origin (`Bring to Front`).
4. Animate text:
   - **`Fly In`** (`0.50 s`, `Smooth End: 1.00 s` or max, `Start: After Previous`), **OR**
   - **`Motion Path > Lines`** (`0.75 s`, `Smooth End`, `Shift`-drag red endpoint so movement is strictly horizontal/vertical).
5. Use **`Animation Painter`** to clone timing across stacked lines, staggering `Delay` (`0.10–0.20 s`).

---

## 5. Multi-Column Kerning Hack & Split-Crop Line Reveal

### True Manual Letter-Spacing (Multi-Column Text Box Hack — LTR Subtitles)
When `Character Spacing > Expanded` maxes out or distributes unevenly:
1. Open **`Format Shape > Text Options > Text Box`**.
2. Set **`Columns`** = exact **number of letters** in the subtitle (e.g., `6` for `DESIGN`).
3. Type one letter, press **`Enter`** after each letter so every character lands in its own equal-width column.
4. Drag the text box width wider or narrower to dial in mathematically even editorial tracking!

### Broadcast Split-Crop Line Reveal (`1.00 s` Morph)
1. Place Title (`Avenir`, **`115 pt`**) above and wide-tracked Subtitle below a centered horizontal divider line (`4.5 pt` weight).
2. **Spellcheck now**, copy both text boxes → **`Paste as Picture`** in the exact same coordinates. **Hide** the editable originals in **`Selection Pane`** (`Alt+F10`).
3. Select the Title picture → **`Picture Format > Crop`** → snap bottom crop edge flush to the horizontal divider line. Snap Subtitle's top crop edge flush to the same line.
4. **Duplicate Slide (`Ctrl+D`)** so you have Slide 1 (Entry), Slide 2 (Hero Hold), Slide 3 (Exit):
   - **Slide 1:** Hold `Shift` and drag the Title picture *down* past the line (hidden by crop) and Subtitle *up* past the line. Animate the horizontal line: **`Fly In` (`From Left`, `1.00 s`, `With Previous`, `Bounce End`)**. Under `Transitions`, **uncheck `On Mouse Click`** and set **`After: 00:00.00`**.
   - **Slide 2:** Apply **`Transitions > Morph` (`1.00 s`)**.
   - **Slide 3:** Duplicate Slide 1, swap line animation to **`Exit > Split (Vertical In, With Previous)`**, and apply **`Transitions > Morph` (`1.00 s`)**.
- *(Single-Slide Variant: skip Morph, use vertical `4.5 pt` line with `Entrance > Split (Horizontal Out)` + text `Fly In (From Left, 1.0 s, Smooth End: Max)` + line `Add Animation > Exit > Split (Horizontal In, After Previous)`.)*

---

## 6. Overlapped Letter-by-Letter Cover & Circular 3D Text

- **Overlapped Letters (LTR only):** Solid BG → single-letter text box (`League Spartan Black`, **`150 pt`**, White, centered) → `Ctrl+D` per letter → rename each in `Selection Pane` → weave Z-order top-to-bottom + soft outer shadow (`Blur: 12 pt`, `Transp: 60%`).
- **Circular Text Around 3D Globe:** Insert `Text Box` (`Poppins ExtraBold`, join phrases with `---` separators) → **`Shape Format > Text Effects > Transform > Circle`** → lock **equal Width & Height** → adjust `Character Spacing` until the ring closes evenly → duplicate to Slide 2 and rotate **`90°`** alongside the 3D globe under **`Morph`**.

---

## 7. Pencil Scribble Drawing Animation (Tip-Pivot Trick)
1. Draw a freeform pen stroke / rainbow line using the **`Draw`** tab.
2. Apply **`Animations > Wipe`** (direction matching stroke flow) or reveal mask to animate the line being drawn.
3. Insert a pencil graphic/icon and place an **invisible circle (`No Fill`, `No Outline`)** twice the pencil's length centered directly at the **pencil tip**.
4. Group `[Pencil + Invisible Circle]` (`Ctrl+G`) so any subtle **`Spin` / `Teeter`** wobble rotates cleanly **around the drawing tip**, never the middle of the shaft!
5. Follow the stroke with a synced `Custom Motion Path` and copy style/timings with **`Animation Painter`**.

---

<!-- ARCHIVED_FULL_SKILL_DETAILS_V7 -->
## Quick Reference Appendix (Archived Verbatim from `SKILL.md`)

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
- [Kinetic Typography, Masks, Glow Titles & Kerning Recipes](./kinetic-text-and-typography-recipes.md) — Exact fonts, `pt` sizes, shadow blur/size percentages, `Bounce End` values, `Repeat` counts, Z-order masks, pencil-tip pivot grouping, and font-pairing matrix.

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

Follow [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) for multilingual execution, 2-round intake (Fast-Track skip + Pre-Build Brief), and Anti-AI-Slop rules.

- **Intake focus:** Confirm (1) text role/copy, (2) effect (Masked, Split-Crop, Typewriter/Cyber `Swivel`, Neon, Arcade, Glitch, Overlapped, Circular 3D, Scribble), (3) font pairing, (4) language/script, (5) dark (`#000000`/`#0B1220`) vs. light canvas + accent HEX, (6) trigger/timing (`0.5–1.5 s`, `After: 00:00.00`) & `.pptx`/`.mp4`/`.gif`.
- **CRITICAL cursive/abugida guard:** **NEVER** apply `Animate text: By letter` or `Morph: Characters` (`byChar`) to Arabic/Persian/Urdu or Indic/Thai — use `By word`, `All at once`, Masked `Fly In`, or `Wipe` (`From Right` RTL / `From Left` LTR). Latin/Cyrillic/Greek allow `0.03 s` Typewriter & `10%` delay `Swivel`; CJK needs `<a:ea>` + `1.35–1.55×` line height (skip extreme `20 pt` tracking).
- **Verify:** Spellcheck *before* `Merge Shapes`/`Paste as Picture` (keep hidden editable backup in `Selection Pane`), zero mask `Shape Outline` leaks, `Start: With Previous` on dual layers, and `Shift+F5` playback check. Pair with [`ppt-merge-shapes-and-image-masking`](../../ppt-merge-shapes-and-image-masking/SKILL.md), [`ppt-multimedia-video-and-mp4-export`](../../ppt-multimedia-video-and-mp4-export/SKILL.md), or [`powerpoint-studio-orchestrator`](../../powerpoint-studio-orchestrator/SKILL.md).
