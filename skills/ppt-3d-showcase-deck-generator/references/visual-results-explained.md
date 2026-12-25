# Visual Results Explained — 8 Live Morph & 3D Motion Demos (Reference Only)

> **REFERENCE DEMO ONLY — NEVER CLONE AS A PROJECT TEMPLATE (`v9.0`):** Every sequence below is rendered from the read-only reference artifact **`templates/PowerPoint_3D_Motion_Showcase.pptx`** (22 slides, 16:9 widescreen, pure English `Segoe UI` LTR, 13 genuine `<p159:morph option="byObject"/>` transitions, `advTm="1400"` auto-advance) purely to document OOXML construction mechanics and test COM export. For any real presentation, **never** clone this file — start from a blank 16:9 canvas via `idea_bank.py --synthesize` → `blueprint.json` (`blueprint_gate.py`) → `ooxml_primitives.py` → `anti_template_gate.py` + `office/validate.py --strict`.

---

## 01. Liquid-Wave Vertical Navigation Sidebar (Slides 1–3)

![Liquid-Wave Vertical Navigation Sidebar](../../../docs/assets/demos/01_liquid_sidebar.gif)

- **Hero Frame:** ![Slide 01](../../../docs/assets/slides/slide_01.png)
- **What Happens:** A custom Bezier white wave bulge glides smoothly down the left rail from Icon `01` (Bulb) → Icon `02` (Chart) → Icon `03` (Target) while the full-bleed background morphs from Magenta (`#D8256A`) → Golden Yellow (`#FAD05A`) → Deep Teal (`#0F766E`). Hero artwork translates vertically on and off the canvas.
- **Construction Secret:**
  - Draw the bulge (`!!d1_wave`) using `<a:custGeom>` cubic Bezier curves **behind** the white sidebar rail (`!!d1_rail`) so the white-on-white left seam is 100% invisible.
  - Place a matched full-bleed rectangle (`!!d1_canvas_bg`) behind all layers so Morph interpolates solid fill hue smoothly instead of cross-fading.
  - Keep `duration="900ms"` and match icon badges (`!!d1_active_puck`, `!!d1_ico0..2`) across all three slides.

---

## 02. Accordion Sliding Folder Tabs (Slides 4–6)

![Accordion Sliding Folder Tabs](../../../docs/assets/demos/02_accordion_tabs.gif)

- **Hero Frame:** ![Slide 02](../../../docs/assets/slides/slide_02.png)
- **What Happens:** Five full-height folder panels (Gold `#F5C400`, Orange `#F97316`, Magenta `#E11D74`, Purple `#7C3AED`, Blue `#2563EB`) act like physical tabbed folders. From Tab `01` open, Tabs `02` & `03` slide cleanly left to reveal the Purple 4-stage funnel (`04`), then Tab `03` slides back right revealing the Magenta analytics monitor and magnifying glass (`03`).
- **Construction Secret:**
  - Spine width = `0.92"`, open panel width = `13.333" - 4 × 0.92" = 9.653"`.
  - Match panel bodies (`!!d2_panel0..4`), top pill handles (`!!d2_handle0..4`), and rotated vertical spine titles (`!!d2_spine_txt0..4`) across every slide.
  - Add a subtle left-edge `<a:outerShdw dir="180">` on each panel so stacked spines read like layered physical cardstock.

---

## 03. Interlocking Expandable Sliding Drawer Cards (Slides 7–9)

![Interlocking Expandable Sliding Drawer Cards](../../../docs/assets/demos/03_sliding_drawers.gif)

- **Hero Frame:** ![Slide 03](../../../docs/assets/slides/slide_03.png)
- **What Happens:** Three crisp white detail drawers start tucked invisibly behind Cyan (`#00B8F4`), Magenta (`#FF2AA8`), and Amber (`#F59E0B`) pills on a light studio canvas (`#F1F3F5`). Drawers `01` & `02` glide out left revealing structured KPI text, then Drawer `01` retracts cleanly while Drawer `03` glides out.
- **Construction Secret (Z-Order Masking):**
  - Layer strictly back-to-front: `Well` → `Drawers (!!d3_drawer0..2)` → `Opaque Canvas Mask (!!d3_mask)` → `Pull Tabs` → `Colored Pills`.
  - No crop animation is needed — closed drawers simply sit behind the opaque mask and right-rail pills with zero text bleeding.
  - Use `duration="850ms"` for snappy drawer mechanics.

---

## 04. 3D Perspective Orbiting Circular Agenda (Slides 10–12)

![3D Perspective Orbiting Circular Agenda](../../../docs/assets/demos/04_orbit_carousel.gif)

- **Hero Frame:** ![Slide 04](../../../docs/assets/slides/slide_04.png)
- **What Happens:** Five blue medallions (`#1D70B8` outer ring, white center, clean icon) orbit clockwise along a tilted 3D perspective ellipse (`#EAECEF` studio canvas). Each medallion physically scales up as it glides into the front spotlight while rear medallions soften into atmospheric blue (`#7CB2E2`).
- **Construction Secret (Ellipse Math):**
  - Center `(6.666", 3.22")`, radii `rx=4.65"`, `ry=1.02"`.
  - Slot angles: `90°` (Front, `2.10"`), `162°` & `18°` (Sides, `1.32"`), `234°` & `306°` (Rear, `0.84"`).
  - Position each node using `x = cx + rx * cos(t)`, `y = cy + ry * sin(t)` and **reorder Z-stack strictly rear-to-front** on every slide so foreground medallions always overlap properly.

---

## 05. Neumorphic Soft-UI Elevated ↔ Inset Motion (Slides 13–14)

![Neumorphic Soft-UI Motion](../../../docs/assets/demos/05_neumorphic_motion.gif)

- **Hero Frame:** ![Slide 05](../../../docs/assets/slides/slide_05.png)
- **What Happens:** Five sculpted discs sharing the exact monochrome base (`#ECEFF1`) smoothly invert between raised pillows (`Elevated`) and pressed sockets (`Inset`) while magenta number pills glide vertically in sync (`duration="950ms"`).
- **Construction Secret (Dual Opposite Shadows):**
  - Because OOXML allows one `<a:outerShdw>` per shape, stack **two identical circles** for Elevated discs:
    - Back circle (`!!d5_hi`): pure white highlight top-left (`dir=225°`, `blur=18pt`, `dist=9pt`, `alpha=92%`).
    - Front circle (`!!d5_disc`): cool gray shadow bottom-right (`dir=45°`, `blur=20pt`, `dist=10pt`, `alpha=48%`).
  - Switch the front circle to `<a:innerShdw dir="45">` (`#78909C`, `alpha=58%`) for recessed Inset depth.

---

## 06. Hanging Pendulum Cards with Reflections (Slides 15–17)

![Hanging Pendulum Cards](../../../docs/assets/demos/06_hanging_frames.gif)

- **Hero Frame:** ![Slide 06](../../../docs/assets/slides/slide_06.png)
- **What Happens:** Five rounded-square tags (Red, Cobalt, Emerald, Magenta, Amber) begin retracted high along a brushed metallic top rail with pins `1..5`. They drop down on stretching strings to staggered pendulum heights with subtle swing tilts (`±2–3°`), then alternate into an opposing wave rhythm.
- **Construction Secret:**
  - Match strings (`!!d6_str0..4`), tags (`!!d6_card0..4`), and floor reflection ovals/rects (`!!d6_refl0..4`).
  - Scale reflection height and opacity inversely with distance to the floor horizon (`y=5.95"`), paired with `<a:softEdge rad="5pt">`, so reflections sharpen naturally as each card drops closer to the floor.

---

## 07. Segmented Speedometer Ratio Gauges (Slides 18–19)

![Segmented Speedometer Ratio Gauges](../../../docs/assets/demos/07_ratio_gauges.gif)

- **Hero Frame:** ![Slide 07](../../../docs/assets/slides/slide_07.png)
- **What Happens:** On an editorial slate-charcoal backdrop (`#121418`), three 180° segmented arc gauges start at `0%` with horizontal left needles and muted dark wedges (`#272B33`). Over `1.0s`, needles sweep smoothly clockwise to **`85%`** (Crimson), **`50%`** (Emerald), and **`72%`** (Amber) as segments illuminate with subtle glow.
- **Construction Secret (Counterweight Needle Pivot):**
  - Build each needle (`!!d7_needle0..2`) inside `<a:custGeom>` spanning `[0 .. 1000]` horizontally with the visible triangle in `[0 .. 522]` and a zero-height hairline counterweight to `1000`.
  - Because the bounding box center is locked strictly on the hub `(cx, cy)`, rotating by `(pct / 100) × 180°` produces zero pivot wobble during Morph.
  - Normalize every `blockArc` wedge adjustment (`adj1`, `adj2`) strictly to `[0 .. 21600000)` sixth-of-a-degree units.

---

## 08. 3D Glass Liquid Tubes & 3D Editorial Card Flip (Slides 20–22)

![3D Glass Liquid Tubes and Flip Cards](../../../docs/assets/demos/08_3d_tubes_and_flip.gif)

- **Hero Frame:** ![Slide 08](../../../docs/assets/slides/slide_08.png)
- **What Happens:** Five translucent glass cylinders resting on brushed teal pedestals fill smoothly from `12%` to **`85%`** (Gold), **`70%`** (Crimson), **`60%`** (Cobalt), **`45%`** (Emerald), and **`90%`** (Violet) while curved top meniscus ovals ride each column. The final frame transitions to a warm editorial paper grid (`#F4F3EE`) showcasing a 3D-tilted dark-charcoal flipped back-face card.
- **Construction Secret (Glass Stack Order):**
  1. Studio floor shadow (`softEdge`) → Brushed teal `CAN` pedestal.
  2. Back translucent glass shell (`alpha=28%`, crisp white rim).
  3. Rising liquid column (`!!d8_liquid0..4`) + bottom oval + floating top meniscus (`!!d8_meniscus0..4`).
  4. **In front of the liquid:** vertical white specular highlight streaks (`alpha=44%` / `30%`) + top ellipse rim.
  5. **Editorial Flip Card (Slide 22):** `<a:scene3d>` with `perspectiveRelaxedModerately` (`lat=6°`, `lon=-15°`, `rev=1.2°`) and `<a:sp3d extrusionH="14pt" extrusionClr="C2410C">`.

---

<!-- ARCHIVED_FULL_SKILL_DETAILS_V7 -->
## Quick Reference Appendix (Archived Verbatim from `SKILL.md`)

# 3D Motion Showcase Deck Generator (Reference Demo Only)

Build a **22-slide 16:9 PowerPoint mechanical reference demo** in crisp English LTR (`Segoe UI` / `Segoe UI Semibold`) containing **8 live multi-slide Morph and 3D motion sequences** — for inspecting OOXML mechanics and verifying PowerPoint COM GIF/PNG export only. **Never clone this demo as a project template**; production decks must be synthesized from scratch via `blueprint.json` + `ooxml_primitives.py`.

---

## Included Resources

| File | Purpose |
| --- | --- |
| [generate_showcase_deck.py](../scripts/generate_showcase_deck.py) | Standalone `python-pptx` builder creating all 22 slides with 13 schema-valid `<mc:AlternateContent><p159:morph option="byObject"/></mc:AlternateContent>` transitions |
| [visual-results-explained.md](./visual-results-explained.md) | Live GIF demos, keyframe flows, exact mechanical build tricks, and OOXML parameters for all 8 motion sequences |

---

## The 8 Live Motion Demos (22 Slides)

| # | Slides | Demo | Live Motion Technique |
| --- | --- | --- | --- |
| 01 | 1–3 | Liquid-Wave Vertical Sidebar | Custom `<a:custGeom>` Bezier wave bulge + color-wash background morph (`#D8256A` → `#FAD05A` → `#0F766E`) |
| 02 | 4–6 | Accordion Sliding Folder Tabs | 5 full-height colored folder panels gliding horizontally across left/right edges |
| 03 | 7–9 | Interlocking Sliding Drawer Cards | Z-order masked white drawers sliding cleanly out from behind colored right-rail pills |
| 04 | 10–12 | 3D Perspective Orbiting Agenda | 5 circular medallions orbiting clockwise along a perspective ellipse (`rx=4.65"`, `ry=1.02"`) |
| 05 | 13–14 | Neumorphic Soft-UI Motion | Dual opposite outer shadows (`#FFFFFF` + `#90A4AE`) morphing into `<a:innerShdw>` sockets |
| 06 | 15–17 | Hanging Pendulum Cards | Top metallic rail with pins `1..5`, stretching strings, tilted tags, and floor reflections |
| 07 | 18–19 | Segmented Ratio Gauges | Exact `<a:prstGeom prst="blockArc">` wedges + counterweight-pivoted rotating needles |
| 08 | 20–22 | 3D Glass Tubes & Card Flip | Layered translucent cylinders with rising meniscus + OOXML `<a:scene3d>` editorial card flip |

---

## Quick Usage

### 1. Build the 22-Slide Showcase PPTX
```bash
python skills/ppt-3d-showcase-deck-generator/scripts/generate_showcase_deck.py
# Custom output path:
python skills/ppt-3d-showcase-deck-generator/scripts/generate_showcase_deck.py --output ./my_showcase.pptx
```

### 2. Verify OOXML Integrity & Morph Count
```bash
python -c "
import zipfile, re
from lxml import etree
p = 'templates/PowerPoint_3D_Motion_Showcase.pptx'
with zipfile.ZipFile(p) as z:
    assert z.testzip() is None
    slides = [n for n in z.namelist() if re.match(r'^ppt/slides/slide\d+\.xml$', n)]
    morphs = sum(etree.fromstring(z.read(s)).find('.//{http://schemas.microsoft.com/office/powerpoint/2015/09/main}morph') is not None for s in slides)
    print(f'Slides: {len(slides)} | Morph transitions: {morphs}')
"
```
Expected output: `Slides: 22 | Morph transitions: 13` (on slides `2, 3, 5, 6, 8, 9, 11, 12, 14, 16, 17, 19, 21`).

### 3. Export Hero PNGs via PowerPoint COM (Windows)
```powershell
$ppt = $null; $pres = $null
try {
    $ppt = New-Object -ComObject PowerPoint.Application
    $pres = $ppt.Presentations.Open((Resolve-Path "templates/PowerPoint_3D_Motion_Showcase.pptx").Path, -1, 0, 0)
    $pres.Export("./scratch_pngs", "PNG", 1920, 1080)
} finally {
    if ($pres) { $pres.Close(); [void][Runtime.InteropServices.Marshal]::ReleaseComObject($pres) }
    if ($ppt)  { $ppt.Quit();   [void][Runtime.InteropServices.Marshal]::ReleaseComObject($ppt) }
}
```
> **Locale Tip:** PowerPoint names exported PNGs using the OS display language. Always rename by matching the trailing slide integer `(\d+)$` so output filenames stay ASCII-safe.

### 4. Render Two-Pass Looping GIFs (`ffmpeg`)
Export the deck through PowerPoint COM to a temporary `.mp4`, inspect duration with `ffprobe`, slice each demo window at `800px` width and `12 fps`, and optimize with two-pass `palettegen` / `paletteuse`:
```bash
ffmpeg -ss <start> -t <len> -i temp.mp4 -vf "fps=12,scale=800:-1:flags=lanczos,palettegen=stats_mode=diff" -y pal.png
ffmpeg -ss <start> -t <len> -i temp.mp4 -i pal.png -lavfi "fps=12,scale=800:-1:flags=lanczos[x];[x][1:v]paletteuse=dither=bayer:bayer_scale=3" -loop 0 out.gif
```

---

## ALWAYS DO / NEVER DO

### ALWAYS DO
- **ALWAYS** prefix matched Morph objects with `!!` (strict `1:1` uniqueness per slide) for smooth physical glides.
- **ALWAYS** normalize OOXML angles (`blockArc`, `scene3d/camera/rot`, `outerShdw/dir`) to `[0 .. 21600000)` (`(deg % 360) * 60000`).
- **ALWAYS** place `<mc:AlternateContent><p159:morph/>` right after `<p:clrMapOvr>` and verify by opening inside real PowerPoint.
- **ALWAYS** run PowerPoint COM inside `try/finally` with `Close()`, `Quit()`, and `ReleaseComObject()`.
- **ALWAYS** inspect exported keyframes visually and check frame-to-frame pixel deltas on generated GIFs.

### NEVER DO
- **NEVER** pass negative values to `shape.adjustments` on `MSO_SHAPE.BLOCK_ARC` — write exact OOXML `<a:gd>` formulas in 60,000ths of a degree.
- **NEVER** commit temporary `.mp4` exports into the repository — keep only lightweight `< 2.5 MB` GIFs and crisp PNGs.
- **NEVER** hardcode personal filesystem paths inside scripts or documentation.

---

## Protocol & Verification Gate

Follow [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) for multilingual execution, 2-round intake (Fast-Track skip + Pre-Build Brief), and Anti-AI-Slop rules.

- **Intake focus:** Confirm (1) all 8 demos/22 slides vs. subset, (2) stock palette (`#D8256A`/`#FAD05A`/`#0F766E`/`#ECEFF1`) vs. brand HEX, (3) LTR vs. localized RTL/CJK (`Segoe UI`/overrides), (4) `1.0–1.5 s` `byObject` Morph/orbit angles, (5) `.pptx` only vs. `1920×1080` PNGs + `800px` `12 fps` GIFs, (6) `--output`, `< 2.5 MB` GIF cap, Windows PowerPoint + `ffmpeg`.
- **RTL & COM safety:** Mirror Liquid-Wave Beziers to right edge, flip Accordion/Drawer direction, counter-rotate Orbit ellipse, set `rtl="1"`/`algn="r"`, bind `a:cs`/`a:ea` slots, keep `option="byObject"`. Wrap COM in `try/finally` (`Close()`, `Quit()`, `ReleaseComObject()`); rename exported PNGs by trailing `(\d+)$` (never hardcode `"Slide"`).
- **Verify:** `z.testzip() is None`, `Slides: 22`, `Morph transitions: 13` (slides `2,3,5,6,8,9,11,12,14,16,17,19,21`), angles `[0..21600000)`, `<mc:AlternateContent><p159:morph>` after `<p:clrMapOvr>`, `1:1` `!!` names, GIF `< 2.5 MB` + frame deltas. Route custom combos via [`powerpoint-studio-orchestrator`](../../powerpoint-studio-orchestrator/SKILL.md).
