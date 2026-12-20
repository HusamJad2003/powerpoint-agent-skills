# Glassmorphism, Frosty Edge, Neumorphism & Lighting Recipes

> Every recipe lists **exact official English Ribbon click paths**, **calibrated numeric specs**, **common traps**, and the **Expected Visual Result**.

---

## 1. Dynamic Glassmorphic Card (`Slide Background Fill` Method)

Produces a frosted-glass UI container over vivid photography—moving or Morphing the card **automatically updates** the blurred image inside it.

### Step-by-Step Recipe
1. **Lock Hero Background (`16:9`):** Insert background photo → `Picture Format > Crop > Aspect Ratio > 16:9`. Fill the entire slide.
2. **Generate Blurred Twin:** Press `Ctrl+D` to duplicate the photo and drag it briefly aside.
   - Apply blur: `Picture Format > Artistic Effects > Blur`.
   - Open `Format Picture > Effects > Artistic Effects` → set **`Radius: 30–100`** (`40` for crisp frosted glass; `100` for smooth dreamy bokeh).
   - *(Optional brighter milky frost)*: Adjust `Format Picture > Corrections > Brightness` slightly upward (`+10%` to `+20%`) before copying.
3. **Bake Blur into Slide Background:**
   - Press **`Ctrl+X`** to cut the blurred photo (so zero blurred copy stays on the canvas).
   - Right-click empty slide canvas → `Format Background > Fill > Picture or texture fill > Clipboard`.
4. **Restore Sharp Foreground:** Center the original sharp `16:9` photo flush across the slide.
5. **Create Translucent Glass Shape:**
   - Insert `Rounded Rectangle` (`Insert > Shapes > Rounded Rectangle`, e.g., `7 cm × 7 cm` or KPI card dimensions).
   - Set `Shape Outline > No Outline`.
   - Set `Format Shape > Fill > Slide background fill`.
6. **Frosty White Inner Edge:**
   - `Format Shape > Effects > Shadow > Presets > Inside Top` (or `Inside Center`).
   - Color: **White (`#FFFFFF`)**, **Transparency: `0%`**, **Blur: `20 pt`** (up to `100 pt` for soft glowing text panels).
7. **Optional Premium Specular Layer (`45°` Glass Sheen + Rim):**
   - Duplicate the Rounded Rectangle (`Ctrl+D`) and align flush on top.
   - Fill: **`Gradient fill`** (`Angle: 45°`, `4` pure white stops alternating transparency from `55%` → `92%` → `85%` → `65%` to mimic diagonal studio light hitting glass).
   - Line: **`Solid line`, White (`#FFFFFF`), `1 pt`, Transparency: `50%`**.
8. **Floating Elevation Shadow:** Add a soft `Outer Shadow` (Color: Black, **Transparency: `70–80%`**, **Blur: `15–20 pt`**, **Distance: `5–8 pt`**).
9. Place sharp white KPI metrics/icons on top and group (`Ctrl+G`).

- **Expected Visual Result:** A crisp frosted glass card refracting real-time blurred pixels from the exact zone behind it, framed by a glowing diagonal icy rim. Dragging or Morphing the card recalculates the frost smoothly.
- **Common Mistake:** Leaving the blurred copy on the canvas instead of pasting into `Format Background > Clipboard`—causes `Slide background fill` to display flat white.

---

## 2. Morph-able Frosted Glass Lens (Circular Spotlight Over Typography)

1. Build a vibrant base composition: bold display typography (e.g., `Hanson`, `190 pt` / `125 pt` with gradient fills) layered over radial-gradient circles sent to back (`Ctrl+Shift+[`).
2. *(Ambient outer glow trick)*: Duplicate the base slide as a picture, apply max Blur (`100`), and send behind a sharp grainy foreground layer.
3. Capture the full slide as a crisp image (`Slide Show` + `Shift+Win+S` or copy/paste as picture) and paste (`Ctrl+V`) full-bleed.
4. Apply `Picture Format > Artistic Effects > Blur` at **maximum radius (`100`)**.
5. Draw a perfect circle (`Shift + Drag`) over the spotlight region.
6. **Exact Selection Order:** Click the **blurred screenshot FIRST**, hold `Shift`, click the **circle SECOND** →
   `Shape Format > Merge Shapes > Intersect`
7. Add icy rim: `Effects > Shadow > Inner` (White) + `Line: 1 pt White, 20% transparency`.
8. Open `Selection Pane` (`Alt+F10`) and rename the lens **`!!lens1`**.
9. Duplicate slide (`Ctrl+D`). On Slide 2, click `Picture Format > Crop`, and drag the **inner lens circle** (NOT the black crop handles!) to a new position. Apply `Transitions > Morph`.
- **Expected Visual Result:** A sleek circular frosted magnifying lens glides across oversized typography, blurring whatever letters pass underneath.

---

## 3. Neumorphic Soft-UI Cards (`#ECEFF1` Elevated & Inset Dual-Shadow Recipes)

Creates sculpted, pillowy, monochromatic UI surfaces extruded directly *out of* or pressed *into* a `#ECEFF1` cool-gray studio canvas—never pure `#FFFFFF` or `#000000`, where opposing shadows vanish!

### Part A: Elevated (Convex / Raised) Dual-Shadow Card
Use for active KPI tiles, floating icon buttons, and hero dashboard panels.

- **Exact Hex Palette:**
  - Slide Background Canvas: **`#ECEFF1`** (`Format Background > Fill > Solid fill`)
  - Card Base Fill: **`#ECEFF1`** (`No Outline`, `Rounded Rectangle` corner radius `~18–22%`)
  - Dark Bottom-Right Shadow: **`#B0BEC5`** (or `#BCC8CE` for softer porcelain look)
  - Light Top-Left Highlight: **`#FFFFFF`**
  - Foreground Text / Icons: **`#263238`** (primary) / **`#607D8B`** (muted) / **`#0284C7`** (active accent)

- **Exact Z-Order Stack (Back → Front):**
  ```text
  [Layer 3 — Front]   Icon + KPI Value + Label (cleanly centered, No Shadow)
  [Layer 2 — Mid]     Elevated Twin Card (!!neu_dark) — #ECEFF1 + Dark Bottom-Right Outer Shadow
  [Layer 1 — Back]    Highlight Twin Card (!!neu_light) — #ECEFF1 + White Top-Left Outer Shadow
  ```

- **Exact Dual Outer Shadow Calibration:**
  | Layer | `Shadow > Outer` Angle | Distance | Blur | Transparency | Color |
  | :--- | :---: | :---: | :---: | :---: | :---: |
  | **Layer 1 (Top-Left Light)** | **`225°`** | **`8 pt`** | **`16 pt`** | **`0%–10%`** | **`#FFFFFF`** |
  | **Layer 2 (Bottom-Right Dark)** | **`45°`** | **`8 pt`** | **`16 pt`** | **`35%–45%`** | **`#B0BEC5`** |

- **Step-by-Step Build:**
  1. Set canvas background to `#ECEFF1`. Draw a `Rounded Rectangle` (`7 cm × 5.5 cm`), Fill `#ECEFF1`, `No Outline`.
  2. Apply the **Bottom-Right Dark Outer Shadow** (`Angle: 45°`, `Dist: 8 pt`, `Blur: 16 pt`, `Transp: 40%`, `#B0BEC5`). Name it **`!!neu_dark`**.
  3. Duplicate flush (`Ctrl+D`), select **`Send Backward`** behind `!!neu_dark`, replace its shadow with **Top-Left Light Outer Shadow** (`Angle: 225°`, `Dist: 8 pt`, `Blur: 16 pt`, `Transp: 5%`, `#FFFFFF`). Name it **`!!neu_light`**.
  4. Place crisp `#263238` content on top and align exact center/middle. *(Dark-mode variant: Canvas `#1E2430`, Dark Shadow `#0D1117`, Light Highlight `#2D3748` at `20%` transp.)*

### Part B: Inset (Concave / Pressed) Dual-Shadow Well
Use for pressed toggle states, recessed icon trays, input slots, and progress bar troughs.

- **Exact Z-Order Stack (Back → Front):**
  ```text
  [Layer 3 — Front]   Recessed Label / Active Dot (muted or accent #0284C7)
  [Layer 2 — Mid]     Inner White Rim Overlay — Fill: No Fill, Outline: No Line, Inside Bottom-Right White Shadow
  [Layer 1 — Back]    Inset Base Shape — Fill: #ECEFF1, Inside Top-Left Dark Shadow
  ```
- **Exact Dual `Shadow > Inside` Calibration:**
  | Layer | `Shadow > Inside` Preset | Angle | Distance | Blur | Transparency | Color |
  | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
  | **Layer 1 (Top-Left Inner Dark)** | **`Inside Top Left`** | **`45°`** | **`5 pt`** | **`12 pt`** | **`35%–45%`** | **`#B0BEC5`** |
  | **Layer 2 (Bottom-Right Inner Light)** | **`Inside Bottom Right`** | **`225°`** | **`5 pt`** | **`12 pt`** | **`0%–12%`** | **`#FFFFFF`** |
  *(Tip: PowerPoint only allows one shadow per shape—stacking a transparent **`No Fill`** duplicate carrying the opposing `Inside` shadow gives true dual-sided concave realism!)*

- **Live Morph Press-In & Ambient Float Interaction:**
  - **Slide 1 (Elevated Button):** Active `#ECEFF1` elevated dual-shadow card (`!!btn_1`).
  - **Slide 2 (Pressed Button):** Swap `!!btn_1`'s outer shadow pair down (`Dist: 0–2 pt, Transp: 100%`) and reveal the stacked Inset well behind it (`Dist: 5 pt`), shifting the label/icon down by `0.06 cm` and switching icon color to `#0284C7`. Apply **`Transitions > Morph`** (`0.55 s`).
  - **Idle Floating Loop:** Group elevated card layers (`Ctrl+G`) → `Animations > Motion Paths > Lines (Down, 0.5 cm)`, `Start: With Previous`, `Duration: 2.00 s`, `Smooth Start: 1.00 s`, `Smooth End: 1.00 s`, **`Auto-reverse: Checked`**, `Repeat: Until End of Slide`. Double-click **`Animation Painter`** and stagger `Delay`: `0.0, 0.2, 0.4, 0.8 s`.
- **Expected Live Motion Outcome:**
  - *What moves out/down:* Clicking or advancing smoothly collapses the raised soft-UI shadows inward so the tile sinks physically *into* the `#ECEFF1` surface while its icon illuminates in accent cyan.
  - *What returns:* Stepping back re-inflates the dual opposite shadows cleanly out of the canvas.

---

## 4. Hanging Pendulum Cards (Top Rail + Vertical Strings + Floor Reflection)

Suspends editorial cards, team portraits, or milestone tags from a sleek horizontal overhead bar so they swing like physical gallery plaques above a glossy floor reflection.

### Palette & Geometry Specs
- **Studio Backdrop:** Soft vertical gradient `#F1F5F9` (top) → `#E2E8F0` (horizon) → `#CBD5E1` (glossy floor edge).
- **Top Overhead Rail:** `Rectangle` across full slide width (`Width: 33.867 cm`, `Height: 0.35 cm`, `Y = 1.2 cm`), `Linear Gradient` brushed metal (`#94A3B8` → `#475569` → `#1E293B`), `No Outline`, shadow (`Angle: 90°, Dist: 5 pt, Blur: 10 pt, Transp: 65%`).
- **Hanging Strings (×2 per card):** Straight vertical lines (`Weight: 1.0 pt`, Color `#475569`, dashed or solid), anchored flush from `Y = 1.4 cm` (rail center) down to card top edge (`Y = 5.0 cm`).
- **Mounting Eyelets / Anchor Pins:** Tiny `Oval` beads (`0.35 cm × 0.35 cm`, `#38BDF8` or `#1E293B`, `No Outline`) perched where each string meets the rail and where it enters the card top border.
- **Hanging Card Body:** `Rounded Rectangle` (`6.0 cm × 8.2 cm`, `#FFFFFF`, `1 pt` border `#CBD5E1`, shadow `Angle: 90°, Dist: 12 pt, Blur: 22 pt, Transp: 72%`).

### Exact Z-Order Stack (Back → Front)
```text
[Layer 5 — Front]   Overhead Mounting Rail + Top Anchor Beads (clips string tops cleanly!)
[Layer 4 — Mid-Hi]  Hanging Card Group (!!pend_1) — Card + Strings + Hidden Top Counterweight!
[Layer 3 — Mid]     Mirrored Floor Reflection Picture (flipped vertical copy, soft fade mask)
[Layer 2 — Low]     Glossy Floor Plane Strip (subtle white horizontal sheen at Y = 15.2 cm)
[Layer 1 — Back]    Studio Backdrop Gradient (#F1F5F9 → #CBD5E1)
```

### The Exact Rail-Pivot Counterweight Trick (No Off-Center Wobble!)
PowerPoint's **`Spin`** and **`Teeter`** animations always rotate around the **center of the object's bounding box**. If you animate just the card + strings, it rotates awkwardly around the middle of the card instead of swinging from the ceiling rail!
1. Measure the exact vertical distance **`L`** from the top rail mounting bead (`Y_rail`) down to the **bottom edge of the card** (`Y_bottom`).
2. Duplicate the vertical string line, mirror it **straight upward above the top rail** by the **exact same length `L`** (so `Y_rail` sits *dead center* in the group's bounding box!), and format the top counterweight line as **`No Line` / `100%` transparent**.
3. Select: `[Card Body + Content + Visible Strings + Invisible Top Counterweight]` → **`Ctrl+G` Group**. Name it **`!!pend_1`** in `Selection Pane`.
4. **Add Pendulum Swing Motion:**
   - Entrance: `Animations > Spin` (`+8°` CW, `0.60 s`, `Smooth End: 0.45 s`), OR
   - Idle Sway: `Animations > Add Animation > Emphasis > Spin` (`+4°` CW, `1.80 s`, `Smooth Start: 0.80 s`, `Smooth End: 0.80 s`, **`Auto-reverse: Checked`**, **`Repeat: Until End of Slide`**).
   - Stagger adjacent cards (`!!pend_2`, `!!pend_3`) with `Delay: 0.35 s, 0.70 s` and alternating angles (`+4°`, `-5°`, `+3.5°`).

### Crisp Floor Reflection Construction
1. Select the finished card **only** (excluding top strings), press **`Ctrl+C` → `Paste Special > Picture (PNG)`**.
2. Go to **`Picture Format > Rotate > Flip Vertical`** and align flush beneath the floor line (`Y = 15.2 cm`, leaving `0.3–0.5 cm` air gap to emphasize floating suspension).
3. Apply **`Picture Format > Transparency`** (**`72%–80%`**) **OR** place a subtle gradient rectangle matching the floor color (`#E2E8F0`: `100%` transp. at top → `0%` transp. at bottom) across the lower half of the reflection so it dissolves seamlessly into the studio surface!
4. Optionally apply `Format Picture > Picture Effects > Reflection > Tight Reflection, touching` for single-click alternative reflections.
- **Expected Live Motion Outcome:**
  - *What rotates/swings:* Each gallery card pivots cleanly from its exact eyelet bead on the overhead bar—strings stay taut and pinned to the rail with zero detachment.
  - *What glides/reflects:* Pairing consecutive slides with `Transitions > Morph` slides new cards along the rail from off-canvas right (slightly tilted `+6°` mid-motion!) and settles them straight (`0°`) above their diffused floor reflection.
  - *What returns:* Clicking back swings the previous card rightward along the rail track back into its resting slot.

---

## 5. Calibrated Shadows, Dark Scrims & Gradient Overlays

### Shadow Calibration Presets (Replace Default Office Shadows!)
| Elevation Tier | Angle | Distance | Blur | Transparency | Best For |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Subtle Lift** | `90°` / `45°` | `4–5 pt` | `10 pt` | `75%–80%` | Compact badges, icons, secondary pills |
| **Card Standard** | `90°` | `5–8 pt` | `16–20 pt` | `70%–80%` | Content & KPI cards |
| **Hero / Floating** | `90°` | `15–20 pt` | `22–30 pt` | `50%–65%` | Feature pop-outs, floating mockups |
| **Polaroid Frame** | `Center` | `0 pt` | `20 pt` | `80%` | Framed photos & cutouts (`Join Type: Miter`) |
| **Soft Frost Edge** | `Inside` | `0 pt` | `20 pt` | `0%` (White) | Glassmorphic borders & frosty containers |

### Photo Contrast Scrim Recipes
- **Full-Bleed Dark Overlay:** Place a slide-sized Black rectangle (`No Outline`) over a photo, set **`Transparency: 45%–60%`** (dark blue-gray `#0F172A` at `45%` creates cinematic depth over monochrome photos!).
- **Directional 2-Stop Gradient Scrim:** Place a rectangle covering the slide with `Linear Gradient`:
  - Stop 1 (Behind text side): Black/Navy, **`25%–40%` transparency**
  - Stop 2 (Open photo side): Same color, **`100%` transparency**
- **Expected Visual Result:** White headlines pop sharply on the text side while photography breathes vividly on the opposite edge—zero harsh boxy contrast strips.

### Image Direct Opacity (No Wrapper Shape Needed)
- Select any photo → `Picture Format > Transparency` → adjust directly from **`0%` to `95%`** for delicate watermarks, texture washes, or background fade layers.

---

## 6. Bonus Lighting, Blur & Soft-UI Surface Presets

- **Alternate Cool Porcelain Neumorphic Base (`#E7E8ED`):** Works alongside `#ECEFF1` (`Format Background > Solid Fill > More Colors > RGB Sliders > #E7E8ED`) for bluish-gray soft-extruded circular controls. *(Never use pure `#FFFFFF` or `#000000` — dual shadows vanish!)*
- **Card-Level Quick Frosted Glass (No Slide BG Needed):** Duplicate hero photo (`Ctrl+D`), resize smaller centered, apply **`Artistic Effects > Blur`** + **`Corrections > Brighter`**, then **`Picture Format > Crop > Crop to Shape > Rounded Rectangle`** (tune corner radius via yellow handle).
- **Textured Grain + Ambient Outer Glow:** Add `Artistic Effects > Film Grain` + max Saturation & Temperature behind frosted lenses; duplicate base slide image, apply max **Blur (`100`)**, and **`Send to Back`** for an ambient halo behind the canvas.
- **Glowing Warm Gradient Backdrop (`40 pt` Soft Edges):**
  1. Full-slide Rectangle (`No Outline`), `Gradient Fill`, **`Angle: 90°`**, Stop 1 **`RGB(255, 175, 0)`** → Stop 2 **`RGB(255, 205, 0)`**.
  2. Corner **Oval** overlapped with **Rectangle** → **`Merge Shapes > Subtract`**, `No Outline`, yellow gradient, **`Effects > Soft Edges: 40 pt`**.
  3. `Ctrl+Drag` duplicate to opposite corner, rotate, shift fill to Orange, tune transparency.
- **Semi-Transparent Hanging Glass Ovals (`2.4"`):** `Oval` (`2.4" × 2.4"`, `Shift+Drag`), `Linear Gradient` **2 stops** (`20%` and `25%` transparency), paired with hanging pins using **`Shadow > Inside Top Left`**.
- **Pure-Black `70%` Photo Wash & `-30%` White-Text Scrim:**
  - Set `Format Background > #000000` + photo **`Transparency: 70%`** — crisp white typography reads vividly with **zero extra scrim shape**!
  - Or darken bright photography via `Picture Format > Corrections > Brightness: -30%` (or `-50%` for scrolling parallax backdrops).
- **Bar Chart Soft-Shadow Card Spec:** Light-gray backing card with **`Transparency: 50%`**, **`Size: 100%`**, **`Blur: 47 pt`**, **`Angle: 70°`**, **`Distance: 4 pt`**.
- **Spotlight / Flashlight Reveal Mask:** Full-slide black rectangle paired with a transparent radial-gradient spotlight mask (and optional `.glb` flashlight model from `CGTrader.com`) to illuminate specific infographic zones on click.

---

<!-- ARCHIVED_FULL_SKILL_DETAILS_V7 -->
## Quick Reference Appendix (Archived Verbatim from `SKILL.md`)

# Glassmorphism, Neumorphism & UI Lighting in PowerPoint

Elevate flat slides into modern translucent, tactile UI surfaces using native **`Artistic Effects > Blur`**, **`Slide background fill`**, **`Inside` shadows**, **specular gradient rims**, and **calibrated drop-shadow depth**.

---

## When to Use This Skill
- Designing translucent **Glassmorphic KPI cards** over vibrant hero photography where text must stay crisp.
- Building movable/Morph-able **frosted-glass spotlight lenses** drifting across bold typography.
- Crafting soft, tactile **Neumorphic cards** with dual opposing highlights and shadows on neutral canvases.
- Balancing busy photographic backgrounds using **dark scrim gradients**, **ambient outer glows**, and **clean card elevation**.

*(Skip heavy blur/glass aesthetics for dense financial spreadsheets or printouts requiring maximum black-on-white contrast.)*

---

## Reference Guide
- [Glassmorphism, Frosty Edge, Neumorphism & Shadow Specs](./glass-neumorphism-and-shadows.md) — Exact numeric recipes for dynamic `Slide background fill` glass cards, specular `45°` white gradient rims, Morph-able frosted lenses, exact `#ECEFF1` Elevated & Inset dual-shadow Neumorphism, Hanging Pendulum Cards with top-rail + vertical strings + floor reflection, dark scrim overlays, and calibrated shadow presets with expected live motion outcomes.

---

## Surface Recipe Quick Matrix
| Aesthetic Surface | Core Mechanism | Key Numeric Spec | Expected Visual Result |
| :--- | :--- | :--- | :--- |
| **Dynamic Glass Card** | Blurred BG in `Format Background > Clipboard` + `Slide background fill` | Blur radius **`30–100`** (`40` ideal) | Real-time frosted blur adapts when dragged |
| **Frosty Glass Edge** | `Shadow > Inside Top/Center` + `45°` gradient rim | White `#FFFFFF`, **`0%` transp.**, **`20 pt` blur** | Subtle icy specular rim catching light |
| **Morph Frosted Lens** | Blurred screenshot + circle → `Merge Shapes > Intersect` | `1 pt` white rim (`20%` transp.), `!!lens1` | Gliding glass magnifying circle across slides |
| **Neumorphic Elevated (`#ECEFF1`)** | Canvas-matched `#ECEFF1` + dual opposite `Outer` shadows | Light `225°` `#FFFFFF` + dark `45°` `#B0BEC5` | Tactile convex card extruded cleanly upward |
| **Neumorphic Inset (`#ECEFF1`)** | Canvas-matched `#ECEFF1` + dual opposite `Inside` shadows | Dark `Inside Top Left` `#B0BEC5` + white `Inside Bottom Right` | Recessed concave well / pressed toggle button |
| **Hanging Pendulum Card** | Top rail + vertical strings + mirror pivot + floor reflection | Sway `±4°–8°`, reflection `72–82%` transp. | Gallery card swings from rail with floor sheen |
| **Photo Contrast Scrim** | Black rectangle / 2-stop gradient above photo | `40–60%` transp. (or `40% → 100%` left→right) | Vivid photo with effortless white-text legibility |
| **Elevated Modern Card** | Soft diffused Outer Shadow (never harsh default!) | Blur **`10–22 pt`**, Dist **`5–20 pt`**, Transp. **`50–80%`** | Crisp floating elevation, zero muddy black halos |

---

## Core Dynamic Glass Workflow (6 Fast Steps)
1. Crop hero photo to `16:9` (`Picture Format > Crop > Aspect Ratio > 16:9`).
2. Duplicate photo (`Ctrl+D`) → apply `Picture Format > Artistic Effects > Blur` (**Radius `40`**; up to `100` for ultra-soft frost).
3. Cut blurred twin (`Ctrl+X`) → right-click canvas → **`Format Background > Fill > Picture or texture fill > Clipboard`**.
4. Center the original sharp photo on top.
5. Draw a Rounded Rectangle (`No Outline`) → set **`Format Shape > Fill > Slide background fill`**.
6. Add white **`Inside`** shadow (`0%` transparency, `20 pt` blur) + optional duplicate `45°` white gradient sheen (`White 1 pt, 50% transparency` outline).

---

## ALWAYS DO / NEVER DO

### ALWAYS DO
- **ALWAYS** paste the blurred background copy into **`Format Background > Clipboard`** so `Slide background fill` tracks pixels dynamically as cards move.
- **ALWAYS** pair translucent cards with crisp high-contrast typography and generous internal padding.
- **ALWAYS** use soft, high-blur, high-transparency shadows (`50–80%` transparency, `10–22 pt` blur) instead of harsh default Office shadows.
- **ALWAYS** rename Morph-able glass lenses with **`!!`** (`!!lens1`) in `Selection Pane` before duplicating slides.

### NEVER DO
- **NEVER** leave the blurred photo sitting on the slide canvas instead of setting it as the Slide Background (makes `Slide background fill` appear solid white!).
- **NEVER** drag the **black crop handles** when moving a Morph-able frosted lens on Slide 2—drag the inner shape so refraction stays aligned!
- **NEVER** apply heavy frosted blur under tiny low-contrast body text (`<12 pt`) or dense tabular reports.
- **NEVER** mix pure harsh `#000000` drop shadows at `0–20%` transparency onto light UI slides.

---

## Protocol & Verification Gate

Follow [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) for multilingual execution, 2-round intake (Fast-Track skip + Pre-Build Brief), and Anti-AI-Slop rules.

- **Intake focus:** Confirm (1) style (Glassmorphism, `#ECEFF1` Neumorphic, Morph `!!lens`, Hanging Pendulum, dark-scrim cards), (2) canvas/ink/1-accent HEX, (3) language/RTL & card count (`3–4` max, `>= 14 pt`), (4) calibration (`Blur 30–100`, scrim `40–60%`, `20 pt` inner rim, shadow `50–80%` transp. / `10–22 pt` blur), (5) static vs. `0.7–1.0 s` `!!lens` Morph / pendulum `±4°–8°`, (6) screen vs. PDF/print (blur flattens poorly).
- **RTL & legibility:** Flip contrast scrims (`40%→100%`) right→left for RTL heroes, mirror padding/numbering/specular rims while keeping one global light source; use stronger strokes (`>= 12 pt`, semi-bold CJK, `1.2–1.35×` line spacing).
- **Verify:** Blurred twin lives in `Format Background > Clipboard` (not stacked), WCAG AA `>= 4.5:1` over brightest photo pixel, opposing Neumorphic shadows (`225°` light / `45°` dark), zero black crop-handle drag on `!!lens`, and `Shift+F5` playback. Handoff via [`powerpoint-studio-orchestrator`](../../powerpoint-studio-orchestrator/SKILL.md).
