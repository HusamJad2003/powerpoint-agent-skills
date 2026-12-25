# Native 3D Animations, Depth Tricks & 3D Card Recipes

Detailed step-by-step playbook for **Simple 3D Motion Graphics** inside Microsoft PowerPoint.

---

## 1. 3D Model Format Controls & `.glb` Asset Standards

- **Path:** `Insert > 3D Models > Stock 3D Models` | `This Device...`
- **Contextual Tab:** `3D Model Format`
  - **3D Model Views:** Instant orthographic/perspective camera presets.
  - **Pan & Zoom:** Crops and zooms the camera inside the object bounding box.
  - **Reset 3D Model:** Restores default orientation and scale.
  - **Scenes:** Animated 3D models (running-person badge) carry up to **~18 embedded animation clips**. Play/Pause with **`Spacebar`** and switch scenes via **`Ctrl + Tab`** or the `Scenes` menu.

| Criterion | Recommended Spec | Why |
| --- | --- | --- |
| Preferred format | **`.glb`** (Binary glTF 2.0) | Self-contained geometry, PBR textures, and clips in one compact file |
| `.fbx` caution | Convert to `.glb` when possible | Office security policies may restrict embedded `.fbx` playback |
| Static formats | `.obj`, `.3mf`, `.stl`, `.ply` | Supported for static meshes (`.stl` / `.ply` lack textures/color) |
| Target file size | **`< 5–15 MB`** per model | Prevents PPTX bloat and keeps Morph at smooth 60 FPS |
| Texture size | `1024×1024` or `512×512` (Low-Poly / Decimated) | Ensures crisp rendering on standard laptops |

---

## 2. All 5 Native 3D Animations — Effect Options Matrix

Select a 3D model -> **`Animations > 3D`** -> **`Effect Options`**:

| Animation | Axis & Direction Options | Amount / Intensity | Typical Duration | Audience-Eye Result |
| --- | --- | --- | --- | --- |
| **Arrive** | `In Place`, `Up`, `Down`, `Left`, `Right`; X/Y/Z axis | Subtle / Strong | `1.00–1.50 s` | The 3D model glides cleanly into perspective from off-angle with soft rotational settling. |
| **Turntable** | Y (vertical spin), X (tilt), Z (roll); CW / CCW; Object vs Scene Center | `Half Spin`, `Full Spin`, **`Continuous`** | `6.00–12.00 s` | Smooth 360° luxury showroom display; pair with `Repeat: Until End of Slide`. |
| **Swing** | Left-Right, Back-Forth, Jump & Swing | **`Small`** / `Strong` | `2.00–3.00 s` | Gentle pendulum motion drawing attention to a hero globe or icon without dizzying rotation. |
| **Jump & Turn** | Rotation direction; Jump height | `Small` / `Strong` | `1.25–1.75 s` | Playful energetic hop + full mid-air spin — ideal for interactive highlights and milestones. |
| **Leave** | `In Place`, `Up`, `Down`, `Left`, `Right` | Subtle / Strong | `0.75–1.00 s` | Clean rotational exit clearing the stage smoothly for the next idea. |

### Pro Combo: Off-Canvas Glide + Continuous Turntable
1. Apply **`Animations > Turntable`** -> **`Effect Options > Continuous`**, **`Timing > Repeat: Until End of Slide`**, `Duration: 8.00 s`.
2. Click **`Animations > Add Animation > Motion Paths > Lines`** — never use the main gallery!
3. Drag the path origin off-canvas, set `Start: With Previous`, `Duration: 1.50 s`, `Smooth End: 0.90 s`.
4. **Result:** The product enters smoothly while already turning under studio lighting.

---

## 3. 2D-to-3D Depth, Bevel, Lighting & Perspective (Zero Blender)

- **Path:** `Right-click > Format Shape > Effects > 3-D Format` & `3-D Rotation`

| Effect | Parameter | Recommended Value | Visual Effect |
| --- | --- | --- | --- |
| **Top Bevel** | Preset / Size | `Circle` or `Relaxed Inset` — `W: 6 pt, H: 4 pt` | Soft specular edge catching light like machined aluminum or glass |
| **Bottom Bevel** | Preset / Size | `Circle` — `W: 4 pt, H: 2 pt` | Grounded back-edge finish |
| **Depth** | Height & Color | `12–36 pt` (15–25% darker than base fill) | Solid extruded slab thickness |
| **Contour** | Width & Color | `0 pt` clean / `1 pt` bright cyan/gold | Optional luminous sci-fi edge highlight |
| **Material** | Surface | `Matte`, `Warm Matte`, `Plastic`, or `Metal` | Controls highlight sheen |
| **Lighting** | Rig & Angle | `Three Point` or `Balanced`, `Angle: 30°–45°` | Studio key + rim + fill light |
| **3-D Rotation** | Preset | `Isometric Top Up` (`X=35°, Y=325°, Z=0°`) | Crisp floating dashboard/card stack |

### Isometric Platform Stack (3 Layers)
1. Stack 3 rounded rectangles (`Layer 1 Base`, `Layer 2 Mid`, `Layer 3 Hero`).
2. Apply identical `Isometric Top Up` rotation + `Depth: 10–14 pt`.
3. Offset Y upward by `1.1–1.3 cm` per layer.
4. Add ambient shadow (`Transparency: 65%`, `Blur: 24 pt`, `Distance: 18 pt`).

### 3D Folded Infographic Ribbon
- Vertical rectangle (`No Outline`) + two right triangles at top/bottom corners (`50%` transparency, one flipped via `Rotate > Flip Horizontal`) + darker gradient backing rectangle behind the fold.

---

## 4. 3D Flipping Photo Cards with Morph

1. Dark canvas (`#0B1220`). Insert a **Rounded Rectangle** (`16 cm × 9 cm`, `No Outline`).
2. Fill front face with a photo (`Format Shape > Fill > Picture or texture fill`).
3. Create back face (title + KPI stats) with `3-D Format > Depth: 4 pt`. Name with `!!` in Selection Pane (`!!card_front`, `!!card_back`).
4. Duplicate slide (`Ctrl + D`).
   - **Slide A:** Scale `65%`, `3-D Rotation: X=0°, Y=0°, Z=0°` (Photo Front).
   - **Slide B:** Scale `100%`, `3-D Rotation: X=0°, Y=180°, Z=0°` (Stats Back — mirror content so text reads cleanly left-to-right).
5. Apply **`Transitions > Morph`** (`2.00 s`) to **both** slides so forward & backward navigation flip smoothly.

---

## 5. Floating Instagram & Neumorphic 3D Cards

### Floating Neumorphic Card Loop
- Group card elements (`Ctrl + G`). Apply `Motion Paths > Lines (Down)` (`~0.4–0.6 cm` travel).
- Set `Start: With Previous`, `Duration: 2.00 s`, `Smooth Start: 1.00 s`, `Smooth End: 1.00 s`, **`Auto-reverse: Checked`**, `Repeat: Until End of Slide`.
- Double-click **Animation Painter** to copy onto remaining cards, staggering delays (`0.0 / 0.2 / 0.4 / 0.8 s`).

### Floating Instagram / Social Card Carousel
- Fan 3 rounded `4:5` photo cards horizontally: Left (`Y=+18°, Scale 85%`), Center (`Y=0°, Scale 112%`), Right (`Y=-18°, Scale 85%`).
- Add `1 pt` white inner border (`75%` transparency) + soft shadow (`Transp 55%, Blur 28 pt, Dist 20 pt`).
- Duplicate slide, shift carousel left by 1 card, apply `Transitions > Morph` (`0.85 s`).

---

## 6. 3D Glowing Charts & Staircase Pie Infographics

### 3D Staircase Pie / Donut Infographic
1. Insert a **Doughnut/Pie Chart** (`Insert > Chart > Doughnut`) with 5–7 equal values; remove title/legend.
2. Cut (`Ctrl + X`) -> **`Paste Special > Picture (Enhanced Metafile / Graphic)`** -> **Ungroup twice** (`Ctrl + Shift + G`).
3. Remove all outlines (`No Outline`). Apply `3-D Rotation > Isometric Top Up` + `Depth: 18–28 pt`.
4. Offset slices vertically into a subtle staircase (`Bring Forward` / `Send Backward`). Add white rotated icons + callout arrows.

### 3D Glowing Accent Bars
- Vertical rounded bars on `#0B1220` filled with 2-stop gradient (e.g., `#38BDF8` -> `#0284C7` or `#F59E0B` -> `#B45309`).
- Apply `Format Shape > Effects > Glow`: matching accent color, `Size: 12–18 pt`, `Transparency: 55–65%`, `Top Bevel: Circle (3 pt)`, and faint tight reflection (`Transparency: 75%`).

---

## 7. 3D Isometric Glowing Pedestal + Split Neon Ring

Stages hero icons, KPI badges, or `.glb` products on an illuminated floating platform wrapped by a luminous neon ring passing *behind* and *in front of* the object.

### Palette & Geometry Specs
- **Stage Background:** `#060B17` radial gradient to `#0F172A` center glow.
- **Pedestal Disc (`Oval`):** `14 cm × 14 cm` (before 3D rotation), Fill `#1E293B`, `No Outline`.
  - `3-D Format > Top Bevel`: `Circle` (`W: 10 pt, H: 6 pt`), `Depth`: **`28 pt`** (Color `#0B1220`).
  - `Material`: `Plastic` | `Lighting`: `Three Point`, `Angle: 35°`.
  - `3-D Rotation`: **`Presets > Isometric Top Up`** (`X=35°, Y=325°, Z=0°`).
- **Neon Ring (`Circle: Hollow`):** `18 cm × 18 cm`, thin stroke, Fill **`#38BDF8`** (`No Outline`), same `Isometric Top Up` rotation.
  - `Format Shape > Effects > Glow`: Color **`#38BDF8`**, `Size: 22 pt`, `Transparency: 48%`.
- **Ambient Floor Pool:** Oval placed beneath pedestal (`#0284C7`, `Soft Edges: 45 pt`, `Transparency: 55%`).

### Exact Z-Order Stack (Back → Front)
```text
[Layer 5 — Front]   Neon Ring FRONT Half-Arc (!!ring_front) — wraps across hero waist
[Layer 4 — Mid-Hi]  Hero Object / .glb Model / Floating Badge (!!hero_item)
[Layer 3 — Mid]     Neon Ring BACK Half-Arc (!!ring_back) — tucks behind hero
[Layer 2 — Low]     3D Isometric Stepped Pedestal Discs (base + glowing accent rim)
[Layer 1 — Back]    Ambient Floor Pool Glow + Deep Radial Gradient Canvas (#060B17)
```

### Step-by-Step Build (True Wrap-Around Split Trick)
1. **Build Stepped Pedestal:** Stack 2 concentric ovals (`15.5 cm` dark matte base + `13.5 cm` glowing top plate with `Contour: 1.5 pt #38BDF8`). Apply identical **`Isometric Top Up`** rotation.
2. **Split the Neon Ring for True 3D Depth:**
   - Draw the `Circle: Hollow` ring, apply `Isometric Top Up` + `Glow (22 pt, #38BDF8)`.
   - Duplicate the ring (`Ctrl + D`) or cut it horizontally into **upper (`!!ring_back`)** and **lower (`!!ring_front`)** halves using a horizontal `Rectangle` → **`Shape Format > Merge Shapes > Fragment`** (keep upper + lower halves, delete the bisecting rectangle!).
   - Place `!!hero_item` vertically **between** `!!ring_back` and `!!ring_front` in **`Selection Pane`** (`Alt + F10`).
3. **Animate / Morph:**
   - Slide A: Pedestal compact (`85%`), `!!hero_item` lowered onto disc, ring glow subtle.
   - Slide B: Pedestal holds anchor, `!!hero_item` levitates upward `+1.4 cm`, `!!ring_front` + `!!ring_back` tilt gently (`Z: +12°` / `-12°`), apply **`Transitions > Morph`** (`1.00 s`).
   - *Optional Continuous Idle:* Apply `Motion Paths > Lines (Up, 0.35 cm, 2.20 s, Smooth Start/End: 1.00 s, Auto-reverse: ON, Repeat: Until End of Slide)` to `!!hero_item`.

- **Expected Live Motion Outcome:**
  - *What moves out:* The hero asset rises cleanly off the glowing disc while passing realistically *through* the split neon halo.
  - *What glows/rotates:* The back and front neon arcs tilt slightly out of phase, framing the hero with true foreground/background occlusion.
  - *What returns:* On reverse navigation, the hero lowers back down onto the pedestal while the ring closes symmetrically.

---

## 8. 3D Glass Cylinder Liquid Tube (Hollow Vessel Construction)

Builds a photorealistic translucent glass cylinder filled with glowing liquid—usable for scientific explainers, capacity meters, or hero product slides.

### Palette & Geometry Specs
- **Background Canvas:** `#0B1220` (dark contrast makes specular glass edges pop).
- **Glass Shell Body:** Vertical `Rectangle` (`4.2 cm × 11.0 cm`), `Linear Gradient` (`0°` horizontal):
  - Stop 1 (`0%`): `#FFFFFF`, `Transp: 72%` (left specular edge)
  - Stop 2 (`22%`): `#E2E8F0`, `Transp: 90%` (clear glass center)
  - Stop 3 (`80%`): `#CBD5E1`, `Transp: 92%`
  - Stop 4 (`100%`): `#FFFFFF`, `Transp: 68%` (right specular rim)
- **Glass Top/Bottom Rim Ovals:** `4.2 cm × 1.0 cm`, Fill `#FFFFFF` (`Transp: 86%`), Line `1.25 pt #FFFFFF` (`Transp: 55%`).
- **Inner Liquid Column:** `3.6 cm` wide (leaving `0.3 cm` glass wall margin on both sides!), `Linear Gradient`: `#22D3EE` → `#0284C7` (or `#34D399` → `#059669`), `No Outline`, `Glow: #06B6D4, 14 pt, Transp: 62%`.
- **Liquid Meniscus Top Oval:** `3.6 cm × 0.85 cm`, Fill `#67E8F9` (25% lighter than body top), `No Outline`.
- **Ground Shadow:** Oval directly under base (`#020617`, `Soft Edges: 22 pt`, `Transp: 45%`).

### Exact Z-Order Stack (Back → Front)
```text
[Layer 6 — Front]   Vertical Specular Highlight Bar (0.35 cm wide, #FFFFFF 70% -> 95% transp.)
[Layer 5 — Mid-Hi]  Front Glass Body Overlay + Top Glass Rim Oval (open lip)
[Layer 4 — Mid]     Liquid Meniscus Top Oval (!!liq_cap) — moves strictly with column top!
[Layer 3 — Mid-Lo]  Inner Liquid Column Body (!!liq_body) — scales vertically from base
[Layer 2 — Low]     Back Glass Wall + Bottom Base Oval (grounded rim)
[Layer 1 — Back]    Soft Floor Reflection Glow matching liquid hue
```

### Step-by-Step Build & Morph Fill Animation
1. Align the bottom glass oval, inner liquid base, and back glass wall on the exact same baseline (`Shape Format > Align > Align Center`).
2. Group nothing across `!!liq_body` and `!!liq_cap` if their heights change independently—keep them as **separate `!!` named objects** so the meniscus oval keeps its crisp ellipse proportions instead of squashing vertically during scaling!
3. **Slide A (Empty / Low State):** Shrink `!!liq_body` downward to `1.0 cm` height flush on the inner base; place `!!liq_cap` directly on top of that `1.0 cm` mark.
4. **Slide B (Filled State):** Drag the **top handle** of `!!liq_body` upward to target height (e.g., `7.8 cm` = `78%`) and move `!!liq_cap` to sit precisely flush over its new top edge.
5. Apply **`Transitions > Morph`** (`1.15 s`, `byObject`).

- **Expected Live Motion Outcome:**
  - *What moves out/up:* The glowing liquid column rises vertically inside the glass wall margins while the glossy meniscus oval rides cleanly on top without stretching.
  - *What stays locked:* Both the outer glass rim, specular vertical sheen bar, and floor shadow stay pinned stationary so the liquid looks strictly *contained*.
  - *What returns:* Stepping backward smoothly drains the liquid column back to baseline while dimming the floor reflection.

---

## 9. 3D Editorial Flipping Cards (True Front/Back Swap Without Mirrored Text)

Solves the #1 PowerPoint card-flip bug: if you rotate a text box straight from `Y=0°` to `Y=180°`, the back face text renders backwards! Use this **two-step midpoint swap** for razor-sharp readable editorial cards.

### Exact Specs
- **Card Dimensions:** `8.5 cm × 11.5 cm` `Rounded Rectangle` (`No Outline`), Dark Studio Canvas `#0B1220`.
- **Front Face (`!!card_front`):** Full-bleed editorial photo + bottom gradient scrim (`#020617`, `35% → 100%`) + serif headline.
- **Back Face (`!!card_back`):** Deep matte slate `#1E293B`, `1 pt` rim `#38BDF8` (`65%` transp.), headline + KPI stats + callout arrow.
- **Ground Shadow:** `Angle: 90°, Distance: 18 pt, Blur: 26 pt, Transp: 55%` (tightens to `Dist: 6 pt` at the `90°` edge midpoint for physical weight!).

### Exact Z-Order & 3-Slide Midpoint Flip Protocol
```mermaid
flowchart LR
  S1["Slide 1: Front Face<br/>!!card_front: Y=0°, Visible<br/>!!card_back: Y=270°, Hidden (0% Opacity)"] -->|"Morph 0.40 s<br/>Advance: After 00:00.00"| S2["Slide 2: 90° Edge Midpoint<br/>Both at Y=90° (Knife-Edge)<br/>Swap Visibility Front→Back"]
  S2 -->|"Morph 0.45 s<br/>byObject"| S3["Slide 3: Readable Back<br/>!!card_front: Y=180°, Hidden<br/>!!card_back: Y=0°, Full Opacity"]
```

1. **Slide 1 (Front View):** Set `!!card_front` to `3-D Rotation: Y=0°`, full visibility. Stack `!!card_back` behind it at `Y=270°` (`Format Shape > Fill/Text: 100% transparency`, or tucked right behind the front card).
2. **Slide 2 (Auto-Advancing Midpoint):** Duplicate Slide 1 (`Ctrl + D`). Rotate `!!card_front` to **`Y=90°`** (paper-thin edge!) and `!!card_back` to **`Y=270°`**. Swap Z-order so `!!card_back` moves **in front** right at the razor edge! Under **`Transitions > Advance Slide`**, uncheck **`On Mouse Click`** and set **`After: 00:00.00`**.
3. **Slide 3 (Back View):** Duplicate Slide 2 (`Ctrl + D`). Rotate `!!card_back` to **`Y=0°`** (text reads perfectly left-to-right!), scale to `108%` for editorial focus, and hide `!!card_front` (`100%` transp.) behind it.
4. Apply **`Transitions > Morph`** (`0.40 s` into midpoint, `0.45 s` out of midpoint). *(Quick single-slide alternative: pair `Exit > Collapse / Stretch` on Front with `Entrance > Stretch` on Back at `0.30 s` each.)*

- **Expected Live Motion Outcome:**
  - *What rotates:* The photo front slices sideways cleanly to a razor-thin vertical edge, seamlessly hands off to the matte back card at `90°`, and swings open to reveal crisp, forward-reading editorial stats.
  - *What stays locked:* Canvas background and neighboring cards remain anchored while the active card pops forward (`108%` scale) with realistic shadow expansion.
  - *What returns:* Reverse transition replays the exact `90°` swap back to the photograph.

---

## 10. 3D Earth / Atom Deep-Space Turntable & Zoom Workflow

Builds a cinematic orbital hero slide—either a `.glb` planet Earth or a pure-vector 3D Atom with tilted glowing orbits—that smoothly spins and dives into detail.

### Palette & Geometry Specs
- **Deep-Space Canvas:** `#030712` radial gradient to `#0C1938` core vignette + subtle scattered white dot stars (`1–2 pt`, `35–75%` transp.).
- **Earth Atmosphere Halo:** `Oval` slightly larger than Earth (`+1.2 cm`), `#38BDF8`, `Soft Edges: 35 pt`, `Transparency: 55%` (placed **behind** the `.glb` Earth).
- **Atom Core Nucleus:** `Oval` cluster or glossy radial sphere (`#F59E0B` → `#B45309`, `Glow: #FBBF24, 24 pt, Transp: 50%`).
- **3 Orbital Rings (`Circle: Hollow`, `0.25 pt` thin ring, `#38BDF8`, `Glow: 10 pt`):**
  - Orbit A: `3-D Rotation: X=65°, Y=20°, Z=0°`
  - Orbit B: `3-D Rotation: X=65°, Y=-20°, Z=60°`
  - Orbit C: `3-D Rotation: X=65°, Y=0°, Z=-60°`
  - *(Split each ring into `back_arc` + `front_arc` via `Merge Shapes > Fragment` so electrons pass physically behind and in front of the nucleus!)*

### Step-by-Step Build & Dual Motion Stack
1. **Slide 1 (Macro Deep-Space Establish):**
   - Place `.glb` Earth (or grouped Atom core + split orbital rings) centered at `Scale: 95%`, named **`!!space_core`**.
   - **Native Continuous Motion (Earth `.glb`):** Apply **`Animations > 3D > Turntable`** (`Effect Options: Continuous`, `Y-axis`, `Duration: 14.00 s`, `Timing > Repeat: Until End of Slide`).
   - **Native Continuous Motion (Atom Vector):** Attach orbiting electron dots along tilted elliptical `Motion Paths > Shapes > Oval` (`Duration: 3.5–5.0 s`, `Smooth Start: 0, Smooth End: 0`, `Repeat: Until End of Slide`) staggered across the 3 rings.
2. **Slide 2 (Orbital Close-Up Zoom):**
   - Duplicate Slide 1 (`Ctrl + D`).
   - Scale `!!space_core` up to **`165%–200%`** and nudge it leftward (`X = 3.0 cm`) so the hero hemisphere fills the left edge.
   - Rotate `.glb` Earth to the target continent (using `3D Model Format > 3D Model Views` or dragging smoothly), **and** scale up the starfield background slightly (`100% → 118%`) for true deep-space parallax!
   - Bring regional callout card + leader line in from the right off-canvas area.
3. **Slide 3 (Return / Next Target):**
   - Duplicate Slide 1 for smooth zoom-out return, OR duplicate Slide 2 and rotate Earth `+75°` toward the next hub.
4. Apply **`Transitions > Morph`** (`Duration: 1.25 s`, `byObject`) on Slides 2 and 3.

- **Expected Live Motion Outcome:**
  - *What rotates:* The planet turns majestically under studio rim light (or electrons zip continuously along split front/back orbital rings).
  - *What zooms/moves out:* Advancing slides smoothly dives the camera toward the target hemisphere while distant stars expand gently behind it and analytical callout cards slide in from off-screen right.
  - *What returns:* Navigating to Slide 3 pulls back smoothly to the full deep-space view with zero jump cuts.

---

## 11. 3D Camera Orbit Morph & Circular Text Equator

```mermaid
flowchart LR
  A["Slide A: Scale 100%, Y=0°, X=10°<br/>BG: Zoom 100%"] -->|"Transitions > Morph<br/>1.00 s | byObject"| B["Slide B: Scale 135%, Y=+45°, X=22°<br/>BG: Zoom 112% + Shift Left"]
  B -->|"Transitions > Morph<br/>0.90 s | byObject"| C["Slide C: Scale 65% (Left), Y=-30°<br/>KPI Card Enters from Right"]
```

- **Buffer Slide Reset Trick:** Insert an invisible duplicate slide with `Transitions > None` (`After: 00:00.00`) whenever you need to reset a 3D model's angle without an awkward cross-screen spin.
- **Circular Text Around a 3D Globe:** `Shape Format > Text Effects > Transform > Circle`, match `Width = Height` (e.g., `12×12 cm`), expand **Character Spacing** with ` --- ` separators, and rotate slightly (`90°`) across Morph slides.

---

## 12. Advanced 3D Recipes: Laptop Emission `.glb`, Window Doors, Page Flip & Photo Cube

### A. Custom-Screen 3D Laptop (`Vectary` `.glb` + `7-Zip` Lighting Fix)
1. **Quick 2D Alternative:** Draw rectangle over laptop photo → insert screenshot → `Shift`-select photo then rectangle → `Merge Shapes > Intersect` (or Picture Placeholder).
2. **True 3D Laptop Screen Asset:** Set `Design > Slide Size` to **`2560 × 1600 px`**, crop screenshot `16:9`, **`Save As > PNG (Just This One)`**.
3. **Bake Emission Texture:** Open `vectary.com > Workspaces` → load laptop 3D model → select `Screen` → upload PNG to **`Emission`** texture → export **`.glb`**.
4. **Animate in PowerPoint:** `Insert > 3D Models > This Device` → **`Animations > Turntable`** (`Continuous`, **`5.0 s`**, `Smooth Start/End: 2.0 s`). *(Also works with hinged opening Morph: keyboard `Y-Rotation 270° → 290°`, screen `0°` over `2.0 s`.)*
5. **Fix Over-Bright 3D Glare (`7-Zip` XML Cleanup):** Close PowerPoint → open `.pptx` archive in **`7-Zip`** → locate and adjust/remove the **4 extra default lights** PowerPoint injects around custom `.glb` models.
- **CRITICAL GOTCHA:** **NEVER group (`Ctrl+G`) a 2D image onto a 3D model** — PowerPoint flattens it and strips all 3D rotation!

### B. Opening 3D Perspective Window Doors (`Morph`)
1. `Blank` slide + Gradient BG. Build window pane (`Frame`, `No Outline`, centered `Rectangle` `Ctrl+G`, semi-transparent glass `Send to Back` → `Ctrl+G`). Duplicate, `No Fill` pane, duplicate again → **`Rotate > Flip Horizontal`** for the right door.
2. Apply **`Bevel > Cross`**, **`3-D Format > Depth: 15 pt`**, **`3-D Rotation > Perspective: Perspective Front`**.
3. Duplicate slide → set each door's **`X Rotation` to `100°–110°`** to swing outward revealing a cropped background photo (`Send to Back`) → apply **`Transitions > Morph`**.

### C. Realistic 3D Book Page Flip (`Alt+4`)
1. Name layers in `Selection Pane` (`BG`, `the book`, page group); Slide 1 = `Fade`, Slide 2 = `Morph`.
2. On Slide 2, select page group → press **`Alt+4`** → `Effects > 3-D Rotation` → set **`Perspective: 60`** **FIRST**, then **`X Rotation: 180°`**.

### D. 3D Photo Cube (`Off Axis 1` Presets)
1. Crop 3 photos to **`1:1`** square (`3.23" × 3.23"`).
2. `Picture Format > Picture Effects > 3-D Rotation`: **`Off Axis 1 Left`**, **`Off Axis 1 Right`**, **`Off Axis 1 Top`**.
3. Align edges cleanly → `Ctrl+G` group → add Bevel. Place `3.23" × 3.23"` base rectangle (`Send to Back`) with **`Perspective Lower Right`** shadow (**`Transp: 65%, Size: 120%, Blur: 9 pt, Angle: 140°, Dist: 108 pt`**).

### E. Custom 3D Key, Astronaut Walk-Out & Sourcing Rules
- **3D Key:** 2 circles + rect + teeth → `Subtract`/`Union` → gold gradient (`No Outline`) → Top/Bottom Bevel + `3-D Rotation` → increment angle across `Morph` slides.
- **Astronaut Photo Walk-Out (`Scene 4`):** Insert cropped Moon surface inside a gallery frame PNG → `Insert > 3D Models > From Online Sources > All Animated 3D Models` → select **`3D Model > Scenes > Scene 4`** (forward walk emerging out of the frame!).
- **Starry Space BG & Solar System:** Set starfield via `Format Background > Clipboard`; hide upcoming planets tiny & `Send to Back`; layer ambient background video (`Start: Automatically`) + bottom black 2-stop gradient scrim **behind** (`Bring to Front` on the 3D model!).
- **Free 3D Asset Sources:** **`sketchfab.com`** (4K `.glb`), **`CGTrader.com`** (free account for specialized props like flashlights), **SketchUp**, and built-in **Stock 3D Models**.
- **2 Critical Slide Show Rules:** (1) **Live mouse spinning does NOT work during Slide Show** — pre-choreograph angles via duplicated slides + `Morph`! (2) Keep **only one active 3D model per Morph sequence**; paste secondary static angles via `Ctrl+X/V > Paste as Picture`. Also **delete entrance animations** on 3D models before Morphing (they conflict!).

---

<!-- ARCHIVED_FULL_SKILL_DETAILS_V7 -->
## Quick Reference Appendix (Archived Verbatim from `SKILL.md`)

# Simple 3D Motion Graphics in PowerPoint

Build studio-grade **3D motion graphics** directly inside **Microsoft PowerPoint 2019 / 2021 / Microsoft 365** — no Blender, Cinema 4D, or After Effects needed.

For deep step-by-step recipes, exact lighting/bevel tables, `.glb` optimization limits, 3D Isometric Glowing Pedestals + Neon Rings, 3D Glass Cylinder Liquid Tubes, 3D Editorial Flipping Cards, and 3D Earth/Atom deep-space Turntable/Zoom workflows, read [native-3d-and-depth-tricks.md](./native-3d-and-depth-tricks.md).

---

## 5 Native 3D Animations (`Animations > 3D`)

| # | Animation | Category | Best Use Case | Recommended Settings |
| --- | --- | --- | --- | --- |
| 1 | **Arrive** | Entrance | Hero reveal rotating smoothly onto stage | `1.00–1.50 s`, `With Previous` |
| 2 | **Turntable** | Emphasis | Continuous 360° studio product display | `Continuous`, `6.00–12.00 s`, `Repeat: Until End of Slide` |
| 3 | **Swing** | Emphasis | Subtle pendulum wobble on globes/icons | `Small / Subtle`, `2.00–3.00 s`, `Repeat: Until End of Slide` |
| 4 | **Jump & Turn** | Emphasis | Energetic hop + 360° flip for highlights | `1.25–1.75 s`, `On Click` |
| 5 | **Leave** | Exit | Smooth spin-away exit before next topic | `0.75–1.00 s`, `After Previous` |

---

## Fast Workflow (4 Steps)

1. **Insert Lightweight 3D Asset:** `Insert > 3D Models > Stock 3D Models` or load a local **`.glb`** (`< 5–15 MB`, low-poly, `1024×1024` textures).
2. **Frame Camera Consistently:** Open **`3D Model Format > 3D Model Views`** and pick a preset angle instead of eyeballing manual drags. Use **`Bring to Front`** on every slide.
3. **Choose Motion Layer:** Apply a native 3D animation (`Turntable`, `Swing`, etc.) OR duplicate the slide (`Ctrl + D`), rotate/scale the model, and apply **`Transitions > Morph`** (`1.00–1.50 s`).
4. **Upgrade Flat 2D Shapes (Zero Blender):** Open **`Format Shape > Effects > 3-D Format`** — add `Top Bevel: Circle (6×4 pt)`, `Depth: 12–36 pt`, `Material: Plastic/Matte`, `Lighting: Three Point (30°–45°)`, and `3-D Rotation: Isometric Top Up`.

---

## Official Microsoft References

- [Get creative with 3D models](https://support.microsoft.com/office/get-creative-with-3d-models-b4923a10-f0ae-4ab6-b258-ba5e13d2a45d)
- [3D animation effects in PowerPoint](https://support.microsoft.com/office/3d-animation-effects-in-powerpoint-744319d6-5cfa-4ebf-8461-8d070bdaff96)

---

## ALWAYS DO / NEVER DO

### ALWAYS DO
- **ALWAYS** prefer `.glb` (Binary glTF 2.0) under `5–15 MB` for smooth 60 FPS embedded playback.
- **ALWAYS** click **`Animations > Add Animation`** when combining `Turntable` with a `Motion Path`.
- **ALWAYS** use **`3D Model Views`** presets when syncing multi-slide camera orbits.
- **ALWAYS** set **`Bring to Front`** on 3D models across every slide in a Morph sequence.
- **ALWAYS** apply `Transitions > Morph` on **both** slides of a 3D Flipping Card if navigating backward during Q&A.
- **ALWAYS** remove chart outlines (`No Outline`) after Paste Special > Ungroup for 3D staircase pie infographics.

### NEVER DO
- **NEVER** click directly inside the main Animations gallery to stack a second effect — it overwrites the first 3D animation.
- **NEVER** place a semi-transparent overlay rectangle in front of a 3D model — it dulls PBR shading and clips mid-rotation.
- **NEVER** Morph two *different* `.glb` model files together; PowerPoint only rotates the *same* 3D object across slides.
- **NEVER** rely on unoptimized `.fbx` files when `.glb` is available; some Office security updates restrict embedded `.fbx` behavior.
- **NEVER** stack multiple active heavy 3D models on a single slide transition — convert secondary silhouettes to static Pictures (`Ctrl + V > Picture`).

---

## Protocol & Verification Gate

Follow [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) for multilingual execution, 2-round intake (Fast-Track skip + Pre-Build Brief), and Anti-AI-Slop rules.

- **Intake focus:** Confirm (1) asset (`.glb`, beveled isometric shapes, 3D flip cards, glass cylinders, globe/orbit), (2) matte/metallic/editorial/dark + Three-Point `30°–45°` lighting, (3) language/RTL flip copy, (4) views (`Isometric Top Up`), bevel `6×4 pt`, depth `12–36 pt`, `Bring to Front`, (5) native 3D anim / `1.0–1.5 s` orbit / clockwise vs. CCW / two-way return Morph, (6) Office 365/2021/2019 & `< 5–15 MB` `.glb` cap.
- **RTL & extruded text:** Mirror flip layouts, pedestal numbering, callouts, and model offset (model left, `rtl="1"` copy right) — never mirror branded `.glb` geometry blindly; keep cursive Arabic/Urdu and dense CJK flat-faced (subtle bevel only) so lighting keeps strokes crisp; zero `byChar` on cursive scripts.
- **Verify:** `.glb` `< 5–15 MB` (no restricted `.fbx`), same instance Morph-paired & `Bring to Front` across slides, no scrim over PBR models, stacked effects via `Add Animation`, bidirectional Morph on both flip slides, 60 FPS `Shift+F5` playback. Handoff via [`powerpoint-studio-orchestrator`](../../powerpoint-studio-orchestrator/SKILL.md).


---

## Wave 3 Addendum — Verified 3D & Spatial Depth Video Index (`v8.2`)

Full 15-technique spatial depth catalog lives in [`COMPOUND_SCENES_AND_MOTION_ATLAS.md`](../../../docs/guides/COMPOUND_SCENES_AND_MOTION_ATLAS.md) and `ppt-compound-scenes-and-choreography-bank` (Skill #29).

| Verified Video ID | Creator | 3D / Spatial Technique |
| :--- | :--- | :--- |
| `[I6_kG4lNyck]` | — | Animated 3D Models (`.glb`) in PowerPoint (AR) |
| `[2-9g6fVL7uQ]` | — | 3D Models & Native 3D Animations walkthrough |
| `[3Qo_Hx21KUc]` | — | Engaging 3D Morph Slide Design |
| `[_st411AugqM]` | — | 3D Porsche Animation + Morph Basics |
| `[2LQDTWyuPq8]` | — | TOYOTA-Inspired 3D Morph Presentation |
| `[71ehsOb5uZc]` | — | Custom-Screen 3D Laptop (`Vectary` Emission `.glb`) |
| `[z8ROEiIM_gQ]` | — | Illuminated 3D glowing chart/diagram (AR) |
| `[aS3LnmPia6s]` | Alex Onepoint | 3D Morph World Map Animation |
| `[4Iy2sR97xrs]` | Time Machine | 3D Solar System Presentation |
| `[AVtUrgN2g_U]` | Luis Urrutia | Planets Morph Transition Step-by-Step |
| `[pWPgb6Bssgs]` | Knowledge for Future | 3D Cube with Auto-Changing Picture Animation |
| `[9lJ7dYeCuvw]` | PowerPoint World | 3D Animated Flipping Book Infographic |
| `[Avz9TJjC3K0]` | Infology | Flipping-Book Animated Infographic (AR) |
| `[dFP4FQQzRm8]` | PowerPoint World | 3D Mouse-Tracking Interactive Model |
| `[433sysIc1AY]` | decktator | 3D Layers of the Earth Exploded Assembly |
| `[cpJHJoen1uQ]` | Presentation Tutor | 3D Moon Z-Order Morph & Outlined Type |

**Bespoke `v9.0` Workflow:** Run `python scripts/pptx_toolkit/idea_bank.py --synthesize --topic "<topic>" --slides N` to pull from the 60 3D-mapped bank ideas, validate `blueprint.json` (`blueprint_gate.py`), author genuine `<a:scene3d>` + `<a:sp3d>` OOXML from scratch via `scripts/pptx_toolkit/ooxml_primitives.py`, and pass `anti_template_gate.py` + `office/validate.py --strict`. *(Never call deprecated `scene_composer.py` presets.)*
