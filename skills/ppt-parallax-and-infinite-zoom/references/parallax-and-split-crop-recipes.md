# Parallax, Split-Crop Title & Infinite Zoom Recipes

Step-by-step builds with exact Z-order stacks, scale factors, and timing math.

---

## 1. Foreground Mountain Cutout Parallax (Title Rising Behind Peak + Atmospheric Mist)

Creates an epic cinema-opener illusion where oversized headline typography rises straight up *from behind* a crisp mountain summit while mist and clouds part across foreground depth layers.

### Palette & Lighting Specs
- **Background Sky Treatment:** Full high-res alpine landscape photo (`Picture Format > Corrections > Brightness: -15%`, subtle cool navy wash `#0F172A` at `18%` transp. if sky is too bright).
- **Mid-Gap Atmospheric Mist Strip:** Rectangle (`Full Width × 5.5 cm`), `Linear Gradient` (`90°` vertical): `#E2E8F0` (`100%` transp. at top) → `#F8FAFC` (`45%` transp. at ridge horizon) → `#E2E8F0` (`100%` transp. at bottom). Softens the base of emerging letters!
- **Hero Display Headline (`!!hero_title`):** Heavy sans/condensed font (`96–130 pt`, bold uppercase, `#FFFFFF`, `Tracking: Loose +4 pt`, Shadow: `Angle: 90°, Dist: 8 pt, Blur: 18 pt, Transp: 50%, Color: #020617`).
- **4 Corner PNG Clouds (`!!cloud_1`..`!!cloud_4`):** Transparent-background cloud cutouts at varied scales (`55%`, `75%`, `110%`, `135%`) and opacities (`35%–70%`).

### Exact Z-Order Stack (Back → Front)
```text
[Layer 5 — Front]   4 Transparent PNG Clouds (!!cloud_1..!!cloud_4, diagonal corner split)
[Layer 4 — Mid-Hi]  Foreground Mountain Peak Cutout PNG (!!fg_peak — Remove Background)
[Layer 3 — Mid]     Hero Title Typography (!!hero_title — rises cleanly from behind peak!)
[Layer 2 — Mid-Low] Atmospheric Mist Gradient Strip (softens lower letter seam behind ridge)
[Layer 1 — Back]    Full Original Mountain Photo (!!bg_sky — 16:9 full-bleed oversized)
```

### Step-by-Step Build (Pixel-Locked Cutout Alignment)
1. **Isolate the Mountain Summit:**
   - Insert full `16:9` mountain photo on Slide 1 and name it **`!!bg_sky`** inside **`Home > Select > Selection Pane`** (`Alt + F10`).
   - Duplicate the photo in-place (`Ctrl + D` + align `Left` & `Top` to exact `0, 0`).
   - Select the top copy → **`Picture Format > Remove Background`**.
   - Use **`Mark Areas to Keep`** to trace the jagged summit ridge line tightly, and **`Mark Areas to Remove`** to erase **every pixel of sky** above the peak. Click **`Keep Changes`**.
   - Rename this foreground cutout **`!!fg_peak`**.
2. **Sandwich Mist & Headline:**
   - Place the atmospheric mist gradient strip directly behind `!!fg_peak` (`Arrange > Send Backward`).
   - Insert **`!!hero_title`** and tuck it strictly **between** the mist strip and `!!fg_peak` in `Selection Pane` so the mountain ridge cleanly occludes its lower half on Slide 1!
3. **Stage Corner Cloud Layers:** Place `!!cloud_1..4` around outer corners (`35%–70%` transp.) **above** `!!fg_peak` so wisps drift in front of the summit.
4. **Build Keyframe States (Exact Scale & Travel Table):**
   | Layer | Slide A (Hidden / Establish) | Slide B (Peak Reveal) | Slide C (Optional Dive Exit) |
   | :--- | :--- | :--- | :--- |
   | **`!!bg_sky`** | `Scale 100%`, centered | `Scale 106%` (`Ctrl+Shift`), shift up `0.8 cm` | `Scale 116%`, darker scrim `40%` |
   | **`!!hero_title`** | Tucked **down behind peak** (`Y = +5.2 cm` below crest) | Rises above crest to upper third (`Y = 3.2 cm`) | Lifts further up & fades `85%` |
   | **`!!fg_peak`** | `Scale 100%`, pinned flush | `Scale 114%` (`Ctrl+Shift`), shift down `0.5 cm` | `Scale 132%`, parts toward bottom |
   | **`!!cloud_1..4`** | Spread far **off-canvas** along 4 diagonal angles | Drift gently into frame corners (`35%–70%`) | Sweep completely across/out off edges |
5. **Apply `Transitions > Morph`** (`option="byObject"`, `Duration: 1.80 s` punchy or `3.80 s` slow cinematic glide) on Slide B (and Slide C).

- **Expected Live Motion Outcome:**
  - *What moves up/out:* The bold title climbs majestically out of the soft misty gap *behind* the jagged mountain silhouette while the background sky drifts slowly (`1.0×`) and the summit rushes subtly toward the viewer (`2.2×`).
  - *What parts:* Outer PNG clouds glide inward along independent diagonal paths across the ridge line without clipping.
  - *What returns:* Navigating back to Slide A smoothly tucks the headline back behind the summit ridge and pulls clouds back out of frame.

---

## 2. Vertical Scrolling Parallax (Multi-Section Story)

1. Use an oversized background image (`Picture Format > Corrections: -50` brightness for contrast; Mac crop shortcut `Shift + C`).
2. Group Slide 1 foreground text (`Ctrl + G`). Place Slide 2's grouped text **below** Slide 1's bottom canvas edge (`Ctrl + Scroll Wheel` to zoom out).
3. Duplicate slide (`Ctrl + D`).
4. On Slide 2, move Slide 1's text **above** the top canvas edge, pull Slide 2's text into center view, and shift the background photo up by a **smaller distance (`~40%` of text travel)**.
5. Apply **`Transitions > Morph`** (`1.50–2.00 s`).

> **Workflow Tip:** Finalize all copy *before* building multi-slide parallax so edits don't require updating mirrored off-canvas copies!

---

## 3. Split-Crop Title Reveal Motion Graphics

Broadcast-style intro where headline and subtitle slice cleanly out of a central horizontal divider line.

```text
[Slide 1 — 0.00 s]  Line Flies In (From Left, 1.00 s, Bounce End)  ───────
                    (Title picture cropped down hidden; Subtitle cropped up hidden)
                    Advance Slide: After 00:00.00 (On Mouse Click UNCHECKED)
                                       │
                                       ▼  Morph 1.00 s
[Slide 2 — 2.00 s]           ▲  TITLE UNFOLDS UP  ▲
                         ───────────────────────────────
                             ▼  SUBTITLE UNFOLDS  ▼
```

### Exact Steps
1. Place bold **Title** above and wide-tracked **Subtitle** below.
   *(Wide letter spacing hack: `Format Shape > Text Options > Text Box > Columns = letter count`, press Enter per letter, resize box width.)*
2. Draw a crisp horizontal divider line (`Weight: 3.5–4.5 pt`) between Title and Subtitle.
3. **Copy both text boxes -> Paste as Picture** directly in place. **Hide** (don't delete!) original editable text boxes inside `Selection Pane`.
4. **`Picture Format > Crop`:** Align Title picture's **bottom** crop handle precisely on the line; align Subtitle picture's **top** crop handle on the exact same line.
5. Duplicate Slide (`Ctrl + D`):
   - **Slide 1 (Hidden):** Shift-drag Title picture *down* past the line until invisible; Shift-drag Subtitle picture *up* until invisible. Give the line **`Fly In`** (`From Left`, `1.00 s`, `With Previous`, **`Bounce End`** ON). In `Transitions > Advance Slide`, uncheck **`On Mouse Click`** and check **`After: 00:00.00`**.
   - **Slide 2 (Revealed):** Apply **`Transitions > Morph`** (`1.00 s`).
   - **Slide 3 (Optional Reverse Exit):** Duplicate Slide 1, swap line animation to **`Exit > Split (Vertical In, With Previous)`**, and apply `Morph` (`1.00 s`).

---

## 4. Newspaper Zoom & Infinite Zoom Chains

### Newspaper / Document Zoom (Quick Method)
1. Prepare the detailed close-up slide (Slide B).
2. On the overview slide (Slide A), go to **`Insert > Zoom > Slide Zoom`**.
3. Resize the thumbnail to sit cleanly inside your newspaper/tablet/frame area.
4. Remove default border & reflection; add **`Zoom > Zoom Effects > Inner Shadow`** for realistic inset depth.

### Chained Infinite Zoom: Earth → Clouds → Vintage Postcard
A continuous 4-slide camera dive plunging from deep space straight through parted clouds into a framed vintage destination postcard—purely using nested scale math, transparency cross-fades, and **`Transitions > Advance Slide > After`**.

#### Palette & Asset Specs
- **Deep-Space Canvas (Slide 1):** `#030712` radial gradient to `#0B1736` + subtle starfield PNG/vector dots (`1–2 pt`, `35–75%` transp.).
- **Earth Sphere (`!!earth_hero`):** High-res transparent PNG globe (`11.5 cm × 11.5 cm` on Slide 1) + behind-layer cyan atmospheric glow oval (`13.2 cm × 13.2 cm`, `#38BDF8`, `Soft Edges: 38 pt`, `Transp: 52%`).
- **4 Cloud-Breach Layers (`!!c_top`, `!!c_btm`, `!!c_left`, `!!c_right`):** Dense wispy transparent PNG cloud banks placed **in front of** the postcard target but expanding outward toward the 4 canvas edges.
- **Vintage Postcard Frame (`!!postcard_group` — `Ctrl + G`):**
  - Cream matte border card: `16.5 cm × 11.0 cm`, Fill `#F5EFE0`, `No Outline`, rotated **`-3°`**, Shadow `Angle: 90°, Dist: 16 pt, Blur: 28 pt, Transp: 55%, Color: #020617`.
  - Inner photo window: `14.8 cm × 9.3 cm` (`Picture Format > Color > Sepia / Warm Tone` + faint grain/vignette).
  - Corner postage stamp badge (`#B91C1C` border, dashed inner rule) + subtle handwritten-style city caption.

#### Exact Z-Order Stack (Back → Front)
```text
[Layer 5 — Front]   4 Parting PNG Cloud Banks (!!c_top, !!c_btm, !!c_left, !!c_right)
[Layer 4 — Mid-Hi]  Earth Globe + Atmosphere Halo (!!earth_hero — swells past frame & fades!)
[Layer 3 — Mid]     Vintage Postcard Group (!!postcard_group — grows from 8% → 100%)
[Layer 2 — Low]     Warm Aerial Horizon / Paper Texture Backdrop (#E8DFCC on Slide 3–4)
[Layer 1 — Back]    Deep-Space Starfield (#030712 radial gradient, scales 100% → 125%)
```

#### 4-Slide Infinite Zoom Choreography & Auto-Advance Table
```mermaid
flowchart LR
  S1["Slide 1: Deep Space<br/>Earth: 100% | Clouds: Tiny 10%<br/>Postcard: Hidden 5%<br/>On Click"] -->|"Morph 1.30 s"| S2["Slide 2: Cloud Breach (Bridge)<br/>Earth: 650% + 90% Transp.<br/>Clouds: Full-Frame Parting<br/>After: 00:00.00 (No Click!)"]
  S2 -->|"Morph 1.25 s"| S3["Slide 3: Vintage Postcard Arrival<br/>Clouds: Off-Canvas 4 Corners<br/>Postcard: 100% (-3° Tilt)<br/>On Click"]
  S3 -->|"Morph 1.15 s"| S4["Slide 4: Interior Close-Up<br/>Postcard: 185% (0° Straight)<br/>Caption & Story Panel In"]
```

| Slide | `!!earth_hero` | `!!c_top..right` | `!!postcard_group` | `Advance Slide` | `Morph Duration` |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **Slide 1 (Establish)** | `100%`, centered, `0%` transp. | `10%`, clustered at Earth center (`95%` transp.) | `5%` hidden behind Earth (`100%` transp.) | `On Mouse Click` | *(start slide)* |
| **Slide 2 (Cloud Breach Bridge)** | `650%` (`Ctrl+Shift`), `88%` transp. | `140%`, overlapping mid-frame (`15%` transp.) | `28%`, crisp center peep-hole (`45%` transp.) | **`After: 00:00.00`** (`On Click` **OFF**) | `1.30 s` |
| **Slide 3 (Postcard Landing)** | `1200%` off-frame, `100%` transp. | Swept **far off-canvas** to 4 edges (`85%` transp.) | **`100%`**, tilted `-3°`, full crisp shadow | `On Mouse Click` | `1.25 s` |
| **Slide 4 (Optional Deep Dive)** | *(removed)* | *(off-canvas)* | `185%` rotated straight to `0°` (fills screen!) | `On Mouse Click` | `1.15 s` |

> **Anti-Stutter Rule:** Never delete `!!earth_hero` or `!!c_top..right` on Slide 3 — keep them pushed off-canvas at `100%` transparency so Morph executes one uninterrupted mathematical zoom curve instead of abruptly snapping! Uncheck **`On Mouse Click`** on Slide 2 (`Advance Slide > After: 00:00.00`) so Slide 2 plays purely as an invisible mid-flight camera breach.

- **Expected Live Motion Outcome:**
  - *What rushes out/past:* The camera hurtles straight toward planet Earth until the continent fills the lens, bursts right through dense layered cloud banks parting smoothly to all 4 corners, and settles calmly onto a tilted `#F5EFE0` vintage destination postcard suspended over a warm textured backdrop.
  - *What rotates/straightens:* Advancing to Slide 4 rotates the tilted `-3°` postcard flush to `0°` while zooming deep into the framed photograph itself.
  - *What returns:* Stepping backward smoothly reverses the dive back out through the clouds into deep space around Earth.

---

## 5. Additional Parallax & Infinite Zoom Patterns

- **Lazy Scroll & Sticky Scroll Parallax (*The Office Lab*):**
  - *Pre-requisite:* Group all foreground content per slide (`Ctrl+G`) and keep a movable backdrop (add text shadow for readability). Build normal slides **first** — adding parallax *afterward* lets you turn off Morph anytime without breaking the deck!
  - **Lazy Scroll (Horizontal/Vertical):** Copy Slide 2's group onto Slide 1 (right/bottom edge), push Slide 2's text farther out so it travels faster, copy Slide 1 onto Slide 2 (left/top, `Send to Back`), hide half of Slide 2's BG off-edge. **Middle slides hold 3 states** (current slide, previous on left, next on right!).
  - **Sticky Scroll:** Keep backgrounds locked stationary while overlapping cropped windows reveal sequentially under `Morph`.
- **3-Level Morph Parallax (*Slides by Sander*):** **Level 1** overlay reveal (copy Slide 1 BG to Slide 2, drag up *less* than foreground) → **Level 2** multi-slide vertical scroll → **Level 3** dark-tinted mountain cutouts parting & reversing back to a closing slide.
- **Differential-Scale `5.00 s` Parallax:** Crop background skyline slightly smaller on Slide 1; on Slide 2 scale midground/foreground (walls, trees) larger with **`Ctrl+Shift`** (center scaling!) while background stays slower; move train/vehicle off-canvas across the frame; **`Transitions > Morph` (`5.00 s`)**, exit via `Transitions > Push`.
- **Universal Motion-Path Parallax (Non-Morph / Older PowerPoint!):** Oversized BG + off-left logo + centered subject → **`Motion Path: Line`** (`Shift`-drag red endpoint horizontally; short travel on BG, full-width on logo, opposite `Left` on subject) — set **all** to **`Start: With Previous`**.
- **Photoshop Pre-Split Option:** Expand image borders using **`Generative Fill`** + isolate foreground subjects with **`Object Selection Tool`**, export transparent PNG layers (BG / mid / subject / FG) — inspired by web `ParallaxLayer` `factor` speed multipliers.
- **Wood-Desk Postcard Frame Specs (*Luis Urrutia*):** Dark wood desk BG → centered `Rectangle` with **`13 pt` pure White border** (`Line Width: 13 pt`) + paper texture via **`Fill > Picture or texture fill > Clipboard`** + **`Freestyle Script`** title → nest `Slide Zoom` / `Morph` dive.
- **Infinite Zoom with Auto-Advancing Intro Video:** Slide 1 full-bleed zoom-in `.mp4` (`Start: Automatically`, **`On Mouse Click` UNCHECKED**, **`After:`** = exact video length) → dives seamlessly into Slide 2 map/paper frame with nested **`Slide Zoom` (`Zoom Border > No Outline`)**.
- **70% Transparent Crop-Pan Reveal:** Pure black BG + photo at **`70%` transparency** cropped 1/4 below edge → Slide 2 pans the **Crop window** up to reveal the hidden quarter while shifting text/clouds upward under `Morph`.

---

<!-- ARCHIVED_FULL_SKILL_DETAILS_V7 -->
## Quick Reference Appendix (Archived Verbatim from `SKILL.md`)

# Parallax Reveals, Split-Crop Titles & Infinite Zoom

Create broadcast-grade camera depth illusions — where titles glide behind mountain peaks, clouds part across the frame, headlines slice out of a laser line, and slides zoom endlessly into each other — purely inside PowerPoint.

Read [parallax-and-split-crop-recipes.md](./parallax-and-split-crop-recipes.md) for exact Z-order layer stacks, Foreground Mountain Cutout + atmospheric mist reveal, Earth-to-Clouds-to-Vintage-Postcard Infinite Zoom chain, scale deltas, auto-advance settings, and troubleshooting.

---

## Technique Selector

| Desired Visual Result | Technique | Key Timing |
| --- | --- | --- |
| Headline rises from *behind* a mountain/building + drifting clouds | **3-Layer Cutout Parallax + PNG Clouds** | `Morph 1.50 – 5.00 s` |
| Editorial scroll down/up with slow horizon drift | **Scrolling Parallax (`Ctrl + G` content)** | `Morph 1.25 – 2.00 s` |
| Title & subtitle slice cleanly out of a horizontal line | **Split-Crop Title Reveal (`Paste as Picture`)** | `Line Fly In 1.00 s` -> `After 00:00.00` -> `Morph 1.00 s` |
| Continuous deep dive through a map/screen/newspaper | **Infinite Zoom + `Slide Zoom`** | `Morph 1.00 – 1.50 s`, `After: 00:01.00` |
| Deep-space planet punch-through to vintage destination card | **Earth → Clouds → Vintage Postcard Chain** | `4` slides, `After: 00:00.00`, `Morph 1.25–1.50 s` |

---

## Parallax Golden Rule

> **Differential speed creates depth!** Never move every layer by the exact same distance or scale.
> - **Background (`BG`):** `1.0×` drift (`Scale 100% → 106%`)
> - **Midground / Title (`Mid`):** `1.6×` drift (rises behind cutout)
> - **Foreground Cutout (`FG`):** `2.2×` drift (`Scale 100% → 114%`, `Ctrl + Shift` center-scale)

---

## Official Microsoft Reference

- [Morph transition: Tips and tricks](https://support.microsoft.com/en-us/office/morph-transition-tips-and-tricks-bc7f48ff-f152-4ee8-9081-d3121788024f)

---

## ALWAYS DO / NEVER DO

### ALWAYS DO
- **ALWAYS** keep the exact Z-order: `[Full Photo] → [Title Text] → [Cutout Foreground] → [PNG Clouds]`.
- **ALWAYS** hide (never delete) original editable text boxes in **Selection Pane** after **`Paste as Picture`** for Split-Crop titles.
- **ALWAYS** uncheck **`On Mouse Click`** and set **`Transitions > Advance Slide > After`** on auto-playing Split-Crop intro or Infinite Zoom bridge slides.
- **ALWAYS** turn off default reflections on `Slide Zoom` thumbnails (`Zoom > Zoom Effects > Reflection > None`).
- **ALWAYS** drag PNG clouds off-canvas along **4 different diagonal angles** for natural convergence.

### NEVER DO
- **NEVER** try to crop a live editable text box in PowerPoint — crop works strictly on **Pictures**.
- **NEVER** move background, midground, and foreground layers by identical distances — kills the 3D parallax illusion completely.
- **NEVER** place hero text *above* the cutout foreground layer — it won't emerge from behind the subject.
- **NEVER** leave **`On Mouse Click`** checked on an auto-zoom transition slide — stalls the Infinite Zoom chain.
- **NEVER** forget that looping media clips pause during a Morph transition and resume only after completion.

---

## Protocol & Verification Gate

Follow [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) for multilingual execution, 2-round intake (Fast-Track skip + Pre-Build Brief), and Anti-AI-Slop rules.

- **Intake focus:** Confirm (1) illusion (3-layer cutout parallax, scrolling parallax, Split-Crop broadcast title, Newspaper/Screen Infinite Zoom, Earth→Clouds→Postcard chain), (2) high-res `16:9` photos/cutouts/clouds, (3) title/scrim/laser accent HEX + display font, (4) language/headline/hidden backup, (5) speeds (`BG 1.0× / Mid 1.6× / FG 2.2×`), Morph (`1.25–5.00 s` drift / `1.00–1.50 s` zoom), `After 00:00.00` auto-advance, reverse zoom, (6) live keynote/kiosk/GIF GPU limits.
- **Script-safe Split-Crop & RTL:** Finalize spelling, diacritics, and RTL shaping *before* `Paste as Picture` — keep original editable box **hidden** (`Eye` off) underneath; pad top/bottom crops for tall Arabic/Indic/CJK glyphs; mirror horizontal drift, laser entry, and postcard order right→left; never use `byChar` on cursive titles.
- **Verify:** `Selection Pane` Z-order (`Full Photo -> Title -> Cutout FG -> PNG Clouds`), differential center-scaling (`Ctrl+Shift`), `On Mouse Click` off + `Advance Slide > After` set on bridges, `Slide Zoom` reflection = `None`, 4 varied cloud exit vectors, tested live (`F5`). Handoff via [`powerpoint-studio-orchestrator`](../../powerpoint-studio-orchestrator/SKILL.md).
