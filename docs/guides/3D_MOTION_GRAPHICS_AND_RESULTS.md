# Simple 3D Motion Graphics, Live Morph Demos & Construction Guide

> **Zero Blender. Zero After Effects. Zero dark generic boxes.**
> Every animation below is built strictly from native PowerPoint shapes, valid OOXML Morph transitions (`<p159:morph option="byObject"/>`), and layered vector geometry inside [`templates/Power_Skills_3D_Motion_Showcase.pptx`](../../templates/Power_Skills_3D_Motion_Showcase.pptx) (**22 slides · 16:9 · 100% pure English LTR**).

- **Programmatic Generator:** [`skills/ppt-3d-showcase-deck-generator/scripts/generate_showcase_deck.py`](../../skills/ppt-3d-showcase-deck-generator/scripts/generate_showcase_deck.py)
- **Skill Reference:** [`skills/ppt-3d-showcase-deck-generator/SKILL.md`](../../skills/ppt-3d-showcase-deck-generator/SKILL.md)
- **Technical Keyframe Breakdown:** [`visual-results-explained.md`](../../skills/ppt-3d-showcase-deck-generator/references/visual-results-explained.md)

---

## Quick Index — 8 Live PowerPoint Motion Demos

| # | Demo | Slides | Key Technique | Live Preview |
| --- | --- | --- | --- | --- |
| 01 | Liquid-Wave Vertical Sidebar | 1–3 | Custom Bezier `<a:custGeom>` + color-wash morph | [`01_liquid_sidebar.gif`](../assets/demos/01_liquid_sidebar.gif) |
| 02 | Accordion Sliding Folder Tabs | 4–6 | Full-height gliding folder spines | [`02_accordion_tabs.gif`](../assets/demos/02_accordion_tabs.gif) |
| 03 | Interlocking Sliding Drawers | 7–9 | Z-order masked drawers sliding behind pills | [`03_sliding_drawers.gif`](../assets/demos/03_sliding_drawers.gif) |
| 04 | 3D Perspective Orbiting Agenda | 10–12 | Parametric ellipse math + dynamic Z-order | [`04_orbit_carousel.gif`](../assets/demos/04_orbit_carousel.gif) |
| 05 | Neumorphic Soft-UI Motion | 13–14 | Dual opposite outer shadows ↔ inner shadow | [`05_neumorphic_motion.gif`](../assets/demos/05_neumorphic_motion.gif) |
| 06 | Hanging Pendulum Cards | 15–17 | Top rail pins, stretching strings & reflections | [`06_hanging_frames.gif`](../assets/demos/06_hanging_frames.gif) |
| 07 | Segmented Ratio Gauges | 18–19 | `blockArc` wedges + counterweight needle pivot | [`07_ratio_gauges.gif`](../assets/demos/07_ratio_gauges.gif) |
| 08 | 3D Glass Tubes & Card Flip | 20–22 | Layered glass cylinders + `<a:scene3d>` tilt | [`08_3d_tubes_and_flip.gif`](../assets/demos/08_3d_tubes_and_flip.gif) |

---

## Demo 1 — Liquid-Wave Vertical Navigation Sidebar (Slides 1–3)

![Liquid-Wave Vertical Navigation Sidebar](../assets/demos/01_liquid_sidebar.gif)

![Hero Keyframe — Slide 01](../assets/slides/slide_01.png)

### How to Build It Manually (Edit Points + Morph)
1. Draw a full-bleed background rectangle (`!!d1_canvas_bg`) in Magenta (`#D8256A`) so Morph smoothly interpolates hue to Golden Yellow (`#FAD05A`) and Deep Teal (`#0F766E`).
2. Add a vertical white rail on the left edge (`x = 0..1.48"`).
3. Shape a curved semicircular bulge (`!!d1_wave`) using `Shape Format > Edit Shape > Edit Points` (smooth Bezier handles top and bottom) and send it **behind** the white rail so the white-on-white left seam disappears.
4. Duplicate the slide, move `!!d1_wave` and the active colored icon puck downward to Icon `02`, swap hero artwork off-stage vertically, and apply **`Transitions > Morph` (`Duration: 0.90 s`)**.

---

## Demo 2 — Accordion Sliding Folder Tabs (Slides 4–6)

![Accordion Sliding Folder Tabs](../assets/demos/02_accordion_tabs.gif)

![Hero Keyframe — Slide 02](../assets/slides/slide_02.png)

### How to Build It Manually
1. Create five full-height vertical folder rectangles (`#F5C400`, `#F97316`, `#E11D74`, `#7C3AED`, `#2563EB`), keeping closed spine width at `0.92"` and active open width at `9.65"`.
2. Add a soft left-edge drop shadow (`dir: 180°`, `blur: 14 pt`, `alpha: 22%`) to every panel so tabs separate physically.
3. Attach matched pill handles (`!!d2_handle0..4`) and rotated vertical labels (`-90°`) at consistent coordinates.
4. On subsequent slides, glide intermediate tab spines cleanly across the opposite edge to expose the next folder workspace (`Morph: 0.90 s`).

---

## Demo 3 — Interlocking Expandable Sliding Drawer Cards (Slides 7–9)

![Interlocking Expandable Sliding Drawer Cards](../assets/demos/03_sliding_drawers.gif)

![Hero Keyframe — Slide 03](../assets/slides/slide_03.png)

### How to Build It Manually (Z-Order Masking Trick)
1. Place three bold rounded pills on the right edge (`#00B8F4` Cyan, `#FF2AA8` Magenta, `#F59E0B` Amber) on a crisp `#F1F3F5` studio canvas.
2. Build three matching white detail drawers **strictly behind** an opaque `#F1F3F5` masking rectangle and behind the colored pills in **`Home > Select > Selection Pane` (`Alt+F10`)**.
3. On Slide 2, pull Drawers `01` & `02` straight left into the open well (`Morph: 0.85 s`).
4. On Slide 3, retract Drawer `01` back behind Pill `01` while sliding Drawer `03` out cleanly. Zero clipping masks required!

---

## Demo 4 — 3D Perspective Orbiting Circular Agenda (Slides 10–12)

![3D Perspective Orbiting Circular Agenda](../assets/demos/04_orbit_carousel.gif)

![Hero Keyframe — Slide 04](../assets/slides/slide_04.png)

### How to Build It Manually (3D Ellipse Math)
1. Draw a flattened oval orbit ring (`w = 9.30"`, `h = 2.04"`) over a soft `#EAECEF` backdrop with an angled architectural ribbon in the upper-left corner.
2. Position five blue medallions (`!!d4_mring0..4`) around the ellipse at `72°` increments using:
   - **Front Spotlight (`90°`):** Diameter `2.10"`, deep `#1D70B8` ring, crisp drop shadow.
   - **Side Nodes (`18°`, `162°`):** Diameter `1.32"`, medium blue ring.
   - **Rear Nodes (`234°`, `306°`):** Diameter `0.84"`, muted `#7CB2E2` ring.
3. Advance every medallion clockwise by one slot on the next slide, **reorder rear-to-front in Selection Pane**, and apply **`Transitions > Morph` (`Duration: 1.00 s`)**.

---

## Demo 5 — Neumorphic Soft-UI Elevated ↔ Inset Motion (Slides 13–14)

![Neumorphic Soft-UI Motion](../assets/demos/05_neumorphic_motion.gif)

![Hero Keyframe — Slide 05](../assets/slides/slide_05.png)

### How to Build It Manually (Dual Opposite Shadows)
1. Match canvas and disc fill color identically (**`#ECEFF1`**) — Neumorphism collapses if the base differs.
2. Because PowerPoint applies one outer shadow per shape, stack two circles for every **Elevated** disc:
   - **Back Circle:** Outer shadow pointing **top-left (`225°`)**, color `#FFFFFF`, `blur: 18 pt`, `dist: 9 pt`.
   - **Front Circle:** Outer shadow pointing **bottom-right (`45°`)**, color `#90A4AE`, `blur: 20 pt`, `dist: 10 pt`, `alpha: 48%`.
3. To morph into an **Inset** socket, fade the white highlight circle and switch the front disc to **Inner Shadow (`45°`, `#78909C`, `alpha: 58%`)** while nudging the disc gently downward (`Morph: 0.95 s`).

---

## Demo 6 — Hanging Pendulum Cards with Floor Reflections (Slides 15–17)

![Hanging Pendulum Cards](../assets/demos/06_hanging_frames.gif)

![Hero Keyframe — Slide 06](../assets/slides/slide_06.png)

### How to Build It Manually (Top Rail & Reflections)
1. Span a brushed metallic horizontal rail across the upper white wall with five colored circular pins (`1..5`).
2. Attach thin vertical string rectangles (`2 pt` wide) linking each pin to a vibrant rounded-square card and a soft-edged floor reflection shape below the horizon line (`y = 5.95"`).
3. Start all cards retracted high near the rail on Slide 1; drop them to staggered lengths with subtle `±2–3°` pendulum tilts on Slide 2 (`Morph: 0.95 s`); alternate odd/even heights on Slide 3 while brightening reflections as cards approach the floor.

---

## Demo 7 — Segmented Speedometer Ratio Gauges (Slides 18–19)

![Segmented Speedometer Ratio Gauges](../assets/demos/07_ratio_gauges.gif)

![Hero Keyframe — Slide 07](../assets/slides/slide_07.png)

### How to Build It Manually (Counterweight Needle Pivot Trick)
1. Build six discrete `blockArc` wedges spanning `180° → 0°` with crisp dark gaps (`4.2°`) over a slate-charcoal backdrop (`#121418`).
2. **Prevent needle wobble:** A plain triangle rotates around its midpoint, drifting off the dial center. Make the needle bounding box **symmetrical across the hub** — left half holds the visible colored pointer; right half holds an invisible counterweight extending the exact same distance past the pivot!
3. Rotate `!!d7_needle0..2` from `0°` on Slide 1 to **`(pct / 100) × 180°`** on Slide 2 (`85% → 153°`, `50% → 90°`, `72% → 129.6°`) while coloring active wedges and revealing tabular KPIs (`Morph: 1.00 s`).

---

## Demo 8 — 3D Glass Liquid Tubes & 3D Editorial Card Flip (Slides 20–22)

![3D Glass Liquid Tubes & Flip Cards](../assets/demos/08_3d_tubes_and_flip.gif)

![Hero Keyframe — Slide 08](../assets/slides/slide_08.png)

### How to Build Both Effects Manually
1. **3D Glass Liquid Tubes (Slides 20–21) — Mandatory Layer Stack (Back → Front):**
   - Soft studio floor shadow → Brushed teal `CAN` pedestal base.
   - Translucent glass back shell (`#FFFFFF`, `alpha: 28%`).
   - Rising gradient liquid column (`!!d8_liquid0..4`) + bottom oval + floating top meniscus ellipse (`!!d8_meniscus0..4`).
   - **Front specular highlights:** thin translucent vertical white streaks (`alpha: 44%` / `30%`) + crisp top glass rim sitting *in front of* the liquid.
2. **3D Editorial Flipping Card (Slide 22):**
   - Place crisp flat front cards on warm editorial paper (`#F4F3EE`) with hairline black borders (`1.25 pt`).
   - Tilt the flipped dark-charcoal center card via **`Format Shape > Effects > 3-D Rotation`** (`X = 6°`, `Y = -15°`, `Perspective Relaxed Moderately`) with a `14 pt` terracotta extrusion depth (`#C2410C`).

---

## Related Skills in This Hub

| Skill | Focus |
| --- | --- |
| [`ppt-simple-3d-motion-graphics`](../../skills/ppt-simple-3d-motion-graphics/SKILL.md) | Native 3D `.glb`/`.fbx` models, 5 3D animations, depth/bevel recipes |
| [`ppt-morph-transition-mastery`](../../skills/ppt-morph-transition-mastery/SKILL.md) | `!!` matching rules, Word/Character Morph, carousel & timeline choreography |
| [`ppt-glassmorphism-neumorphism-and-lighting`](../../skills/ppt-glassmorphism-neumorphism-and-lighting/SKILL.md) | Dual opposite shadows, frosted surfaces, ambient lighting, specular rims |
| [`ppt-motion-paths-and-looping-animations`](../../skills/ppt-motion-paths-and-looping-animations/SKILL.md) | Waterfall delays, bounce physics, spinning donuts & Audio Bookmark loops |
| [`ppt-3d-showcase-deck-generator`](../../skills/ppt-3d-showcase-deck-generator/SKILL.md) | Automated `python-pptx` deck generation, GIF slicing, and PNG export |
