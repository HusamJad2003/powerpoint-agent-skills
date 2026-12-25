# Morph Rules, Keyframe Choreography & OOXML Spec

Complete technical guide covering every core **Morph transition** mechanic and `[MS-PPTX]` OOXML implementation.

---

## 1. Point A → B → C Choreography Workflow

1. **Build Point B (Readable Hero State) First:** Final alignment, legible typography, clean margins.
2. **Duplicate Backward to Point A (`Ctrl + D`):** Move incoming elements off-canvas, shrink cards, or dim/hide secondary items (`Transparency = 100%`).
3. **Duplicate Forward to Point C (`Ctrl + D`):** Push Point B elements off-canvas on the opposite side and glide Point C content in.
4. **Apply `Transitions > Morph`** to **Point B** and **Point C** (`0.80–1.10 s`).

```mermaid
flowchart LR
  A["Slide A: Incoming Off-Canvas<br/>Hero Centered / Scaled"] -->|"Morph 0.90 s<br/>byObject"| B["Slide B: Final Readable Layout<br/>Action Title + Proof Visuals"]
  B -->|"Morph 0.90 s<br/>byObject"| C["Slide C: Old Exit Left<br/>Next Module Glides In Right"]
```

---

## 2. Staggered Off-Canvas Ladder (Natural Speed Variation)

Because Morph moves every element during the **same** transition duration, distance controls speed:
- Drag **Item 1** `4 cm` off the slide edge -> glides smoothly and slowly.
- Drag **Item 2** `10 cm` off the edge -> moves faster.
- Drag **Item 3** `18 cm` off the edge -> sweeps rapidly into lock!
- **Result:** Effortless, organic staggered arrival with zero manual delay bars in Animation Pane.

### Smooth Background Fade-In Trick
- Copy **Slide B's new background photo** onto **Slide A**, choose **`Send to Back`**, and set **Image Transparency = `100%`**. During Morph, the new scene gently cross-dissolves while foreground cards glide seamlessly.

---

## 3. Crop-Expand Photo Zoom (`Picture Format > Crop`)

- **Path:** `Picture Format > Crop`
- **Two distinct handle colors:**
  - **Black Handles (Crop Frame):** Control the visible mask window — expand to full 16:9 (`13.333" × 7.5"`) on Slide B.
  - **White Handles (Source Image):** Control zoom/pan of the underlying photograph *inside* the frame.
- **Editorial Dark Hero Overlay:** Set background photo to Black & White (`Format Picture > Picture Color`), then overlay a `#0B1220` rectangle at **`45%–60%` transparency** (`No Outline`).

---

## 4. Object Spotlight (Grayscale-to-Color Focus Morph)

1. Place a full **grayscale** team/product photo on the slide.
2. Duplicate the exact same photo directly on top in **full color**.
3. Crop the color copy (`Picture Format > Crop > Crop to Shape > Oval` or `Rectangle`) onto **Person / Item 1**.
4. Duplicate slide (`Ctrl + D`). On Slide 2, keep the **same** color photo object and move its crop window onto **Person / Item 2**.
5. Apply **`Transitions > Morph`** (`0.80–1.00 s`).
- **Rule:** Both the grayscale background AND the cropped color copy must exist on **both** slides so Morph interpolates the moving color lens cleanly.

---

## 5. Rotating Circular Carousel & Timeline Wheel

1. Start with a wide panoramic photo + optional dark overlay (`60%` opacity, `No Outline`).
2. Draw a center circle (2-stop Eyedropper gradient, `No Outline`) and an outer ring (`Circle: Hollow`, `No Fill`, gradient stroke).
3. Place 6 numbered nodes evenly around the outer ring (`Shift`-drag for exact `1:1` circles so rotation never wobbles). **Group (`Ctrl + G`) ring + nodes!**
4. *Background-Matched Cutout Variant:* `Circle: Hollow` + `Rectangle` -> `Shape Format > Merge Shapes > Subtract`. Fill the cutout wheel with **`Slide Background Fill`** and apply `Shadow > Center` (`30%` transparency, `40 pt` blur).
5. Duplicate Slide (`Ctrl + D`):
   - Rotate **outer ring** `90° Counterclockwise`.
   - Rotate **inner circle** `45° Clockwise` (counter-rotation feels engineered!).
   - Shift wide panoramic background left and scroll descriptions vertically.
6. Apply **`Transitions > Morph`** (`0.75–1.00 s`) across all stages.

---

## 6. Liquid-Wave Sidebar (`Edit Points` + Morph)

Creates an organic vertical navigation bar whose curved liquid bulge flows smoothly up and down to hug the currently active icon—just like a modern mobile tab indicator.

### Palette & Geometry Specs
- **Main Stage Background:** `#F4F6FA` (light slate canvas) or `#0B1220` (dark executive canvas).
- **Liquid Sidebar Fill:** `#1E293B` (dark rail) or `#0F766E` (teal accent rail), `No Outline`.
- **Active Icon Pill / Cutout Dot:** `#38BDF8` (cyan) or `#FFFFFF` (`1.6 cm × 1.6 cm` perfect circle).
- **Sidebar Elevation Shadow:** `Format Shape > Effects > Shadow > Outer > Offset Right` (`Color: #0F172A`, `Angle: 0°`, `Distance: 6 pt`, `Blur: 18 pt`, `Transparency: 72%`).

### Exact Z-Order Stack (Back → Front)
```text
[Layer 4 — Front]   Slide Content Group (per active section)
[Layer 3 — Mid-Top] Active Indicator Circle (!!wave_dot) + Nav Icons (!!icon_1..!!icon_4)
[Layer 2 — Mid-Low] Liquid-Wave Sidebar Shape (!!wave_rail)
[Layer 1 — Back]    Solid Canvas Background (#F4F6FA)
```

### Step-by-Step Build
1. **Create Base Sidebar:** Insert a `Rectangle` flush along the left edge (`Width: 2.6 cm`, `Height: 19.05 cm` for 16:9 widescreen, `No Outline`). Apply fill `#1E293B` and the right-side soft shadow above.
2. **Place 4 Navigation Icons:** Align icons vertically at `Y = 4.0, 7.5, 11.0, 14.5 cm`, centered horizontally inside the rail (`X = 1.3 cm`). Name them `!!icon_1` through `!!icon_4` in **`Home > Select > Selection Pane`** (`Alt + F10`).
3. **Carve the Liquid Bulge with `Edit Points`:**
   - Select the sidebar rectangle → **`Shape Format > Edit Shape > Edit Points`**.
   - Hold `Ctrl` and click along the **right vertical edge** to add **3 new vertex points**:
     - **Point A (Top shoulder):** `1.6 cm` above Icon 1's center.
     - **Point B (Peak / Crest):** aligned horizontally with Icon 1's center.
     - **Point C (Bottom shoulder):** `1.6 cm` below Icon 1's center.
   - Right-click each of Points A, B, and C → choose **`Smooth Point`** (essential so there are no jagged kinks!).
   - Drag **Point B** rightward by `+1.2 cm` (or inward by `-1.1 cm` for an inverted concave notch!) and pull the white Bezier tangent handles symmetrically to form a fluid S-curve wave enveloping `!!icon_1`.
   - Rename the sidebar **`!!wave_rail`**.
4. **Place Active Indicator Dot:** Insert an `Oval` (`1.4 cm × 1.4 cm`, `#38BDF8`, `No Outline`, shadow: `Angle: 90°, Distance: 4 pt, Blur: 10 pt, Transp: 65%`) centered on Icon 1's crest. Name it **`!!wave_dot`**.
5. **Duplicate Slide (`Ctrl + D`) for Section 2:**
   - Select `!!wave_rail` → **`Shape Format > Edit Shape > Edit Points`**.
   - *Critical rule:* **Never delete or add new vertices on Slide 2!** Morph smoothly interpolates Bezier vertices *only* when the point count matches exactly.
   - Slide **Points A, B, and C** downward as a trio to wrap around `!!icon_2` (resetting the old bulge edge back to straight vertical `X = 2.6 cm`).
   - Move `!!wave_dot` vertically to `!!icon_2`, swap off-canvas content panels (Slide 1 exits upward/left, Slide 2 enters from below/right).
6. Apply **`Transitions > Morph`** (`option="byObject"`, `Duration: 0.75 s`) on Slides 2, 3, and 4.

- **Expected Live Motion Outcome:**
  - *What moves out:* Previous section content glides off-stage left/up while the previous icon shrinks back to its resting column X-position (`1.3 cm`).
  - *What morphs/rotates:* The vertical edge of `!!wave_rail` ripples smoothly down the sidebar like liquid mercury, carrying the glowing `!!wave_dot` pill directly beneath the newly active icon while nudging that icon slightly rightward.
  - *What returns:* Clicking back to an earlier slide reverses the wave crest fluidly up the rail back to its exact resting curve.

---

## 7. Accordion Sliding Folder Tabs (Move-Out & Return Choreography)

Recreates physical filing-cabinet folder tabs stacked cleanly along the canvas edge: selecting any tab pulls that entire sheet forward while the previous sheet tucks neatly back into the deck.

### Palette & Geometry Specs
- **Backdrop Canvas:** `#E2E8F0` (cool studio gray).
- **4 Folder Tab Colors (Left → Right / Stacked):**
  - Tab 1 (`Overview`): `#1E3A8A` (Navy) | Sheet Fill: `#FFFFFF`
  - Tab 2 (`Strategy`): `#0F766E` (Teal) | Sheet Fill: `#F8FAFC`
  - Tab 3 (`Finance`): `#B45309` (Amber) | Sheet Fill: `#FFFBEB`
  - Tab 4 (`Roadmap`): `#334155` (Slate) | Sheet Fill: `#F1F5F9`
- **Unified Card Shadow:** `Angle: 180°` (leftward cast shadow onto the sheet beneath), `Distance: 8 pt`, `Blur: 20 pt`, `Transparency: 68%`, Color `#0F172A`.

### Exact Z-Order Stack (Back → Front)
```text
[Layer 5 — Front]   Folder Tab 4 Group (!!folder_4) — right-edge ear + full panel
[Layer 4 — Mid-Hi]  Folder Tab 3 Group (!!folder_3)
[Layer 3 — Mid-Lo]  Folder Tab 2 Group (!!folder_2)
[Layer 2 — Low]     Folder Tab 1 Group (!!folder_1) — initial active expanded sheet
[Layer 1 — Back]    Solid Canvas Background (#E2E8F0)
```
*(Each folder group is built by uniting a main `Rectangle` (`22 cm × 15.5 cm`) with a protruding `Rounded Rectangle` tab ear (`1.4 cm × 3.8 cm`, staggered downward vertically at `Y = 1.5, 5.1, 8.7, 12.3 cm`) via **`Shape Format > Merge Shapes > Union`**.)*

### Step-by-Step Build & Move-Out / Return Math
1. **Build Resting Collapsed Dock (Slide 1 — Tab 1 Open):**
   - `!!folder_1`: Main body fully visible (`X = 2.0 cm` to `24.0 cm`).
   - `!!folder_2`: Tucked rightward so only its narrow `1.8 cm` spine + protruding ear peek out (`X = 25.0 cm`, body extending off-canvas right).
   - `!!folder_3`: Stacked `1.8 cm` further right (`X = 26.8 cm`).
   - `!!folder_4`: Stacked `1.8 cm` further right (`X = 28.6 cm`).
   - Keep each folder's title text rotated or neatly placed inside its ear + main sheet content hidden on tucked folders (or off-stage inside the body).
2. **Slide 2 — Tab 2 Moves Out (Tab 1 Stays Left):**
   - Duplicate Slide 1 (`Ctrl + D`).
   - Drag **`!!folder_2`** leftward from `X = 25.0 cm` to `X = 3.8 cm` (revealing its full body right over `!!folder_1`'s body, leaving `!!folder_1`'s ear + `1.8 cm` colored spine exposed on the left!).
   - Keep `!!folder_3` and `!!folder_4` docked neatly on the right rail (`X = 26.8 cm`, `28.6 cm`).
3. **Slide 3 — Tab 3 Moves Out (Tab 2 Returns Left, Tab 1 Remains Tucked):**
   - Drag **`!!folder_3`** leftward to `X = 5.6 cm`, leaving both `!!folder_1` and `!!folder_2` visible as a stepped left accordion rail!
4. **Slide 4 — Return Choreography (Jump Back to Tab 1):**
   - Duplicate Slide 1 as Slide 4 (or slide `!!folder_2`, `!!folder_3`, and `!!folder_4` simultaneously back rightward to `X = 25.0, 26.8, 28.6 cm`).
5. **Apply `Transitions > Morph`** (`option="byObject"`, `Duration: 0.85 s`) on **all** slides (1–4). *(Tip: hyperlink each ear to its exact target slide using `Insert > Link > Place in This Document` for click-to-open interactive accordion decks!)*

- **Expected Live Motion Outcome:**
  - *What moves out:* Clicking Tab 2 smoothly glides the entire Tab 2 sheet across the canvas from the right dock, sliding straight over Tab 1's content without flicker.
  - *What shifts/compresses:* Previous tabs stack into a clean, stepped colored bookmark rail on the left edge showing the viewer's exact progress.
  - *What returns:* Selecting Tab 1 sweeps Tabs 2, 3, and 4 back to the right rail in unison, revealing the original sheet untouched.

---

## 8. Interlocking Z-Order Sliding Drawer (Cutout Window Mask)

An architectural pocket-drawer illusion where a hidden detail panel slides cleanly *out of* a visible wall seam or recessed frame—never awkwardly floating over the frame border.

### Palette & Geometry Specs
- **Outer Housing / Facade Mask:** `#0F172A` (matte navy) or `#F8FAFC` (crisp studio white matching slide background).
- **Recessed Pocket Cavity (Back Wall):** `#1E293B` (darker tone inside the slot for realistic depth).
- **Sliding Drawer Panel:** `#FFFFFF` body with `4 pt` top accent bar `#38BDF8` (`No Outline`).
- **Drawer Handle / Tab Pull:** `#38BDF8` pill (`0.5 cm × 3.0 cm`) with `Shadow: Angle 0°, Dist 4 pt, Blur 10 pt, Transp 60%`.
- **Drawer Cast Shadow:** `Angle: 0°` (casts rightward as drawer emerges), `Distance: 10 pt`, `Blur: 22 pt`, `Transparency: 65%`, Color `#020617`.

### Exact Z-Order Stack (Back → Front)
```text
[Layer 4 — Front]   Front Facade / Masking Cover Wall (!!facade_wall) + Drawer Handle on outer seam
[Layer 3 — Mid-Top] Sliding Drawer Content Group (!!drawer_panel) — title, KPIs, callout button
[Layer 2 — Mid-Low] Recessed Cavity Shadow Strip (thin dark gradient, 100% -> 25% transp.)
[Layer 1 — Back]    Background Stage & Main Hero Card (!!hero_anchor)
```
> **Interlocking Secret:** The masking wall (`!!facade_wall`) sits **in front of** the drawer when closed (`Send Backward` applied to `!!drawer_panel` so it tucks cleanly *under* the facade seam). Optionally cut a window aperture inside `!!facade_wall` using **`Shape Format > Merge Shapes > Subtract`** (select `facade_wall` FIRST, aperture rectangle SECOND) to let the drawer peek through a recessed slot!

### Step-by-Step Build
1. **Build Slide 2 (Open Drawer State) First:**
   - Place the main hero frame on the left half (`X = 1.5 cm` to `15.5 cm`) inside `!!hero_anchor`.
   - Build the sliding drawer group **`!!drawer_panel`** (`11.0 cm × 12.0 cm`) emerging cleanly to the right (`X = 15.5 cm` to `26.5 cm`), with handle **`!!drawer_pull`** docked on its outer right edge (`X = 26.5 cm`).
   - Place a vertical inner-lip shadow rectangle (`0.8 cm` wide, linear gradient `#020617` `55%` transp. → `100%` transp.) immediately along the vertical seam at `X = 15.5 cm` so the drawer appears physically *inside* the slot.
   - Ensure **`!!hero_anchor` + left facade cover** sit **above** `!!drawer_panel` in **`Selection Pane`** (`Alt + F10`).
2. **Duplicate Backward to Slide 1 (Closed Drawer State):**
   - Select **`!!drawer_panel`** and **`!!drawer_pull`** → drag straight **left** (`Shift`-drag to lock Y axis!) completely *behind* `!!hero_anchor` until only the glowing `!!drawer_pull` handle peeks out past `X = 15.5 cm`.
3. **Optional Slide 3 (Swap Drawer B):**
   - Add a second drawer **`!!drawer_panel_b`** stacked on the exact same vertical track behind `!!hero_anchor`. On Slide 3, retract `!!drawer_panel` left *back into* the slot while sliding `!!drawer_panel_b` outward to the right.
4. Apply **`Transitions > Morph`** (`option="byObject"`, `Duration: 0.70 s`) across Slides 1 → 2 → 3.

- **Expected Live Motion Outcome:**
  - *What moves out:* `!!drawer_panel` glides cleanly sideways from *behind* the vertical hero seam—clipped crisply at the interlocking facade border with zero stray edge bleed.
  - *What stays locked:* The outer facade wall, recessed seam shadow strip, and hero headline remain anchored rock-solid.
  - *What returns:* On Slide 3 (or stepping back to Slide 1), the drawer retracts smoothly back inside the slot while the pull tab snaps flush against the seam.

---

## 9. Official `[MS-PPTX]` OOXML Morph Transition Snippet

Per Microsoft Open Specifications **`[MS-PPTX]`**:
- **Namespace:** `http://schemas.microsoft.com/office/powerpoint/2015/09/main` (`p159`)
- **Element:** `<p159:morph option="byObject|byWord|byChar"/>` (`CT_MorphTransition` / `ST_TransitionMorphOption`)
- **Wrapper:** Mandatory `<mc:AlternateContent>` with `<mc:Fallback><p:transition><p:fade/></p:transition></mc:Fallback>` for older PowerPoint builds.
- **Schema Child Order:** Insert **after** `<p:cSld>` and `<p:clrMapOvr>`, and **before** `<p:timing>`.

```python
from lxml import etree

P_NS = "http://schemas.openxmlformats.org/presentationml/2006/main"
MC_NS = "http://schemas.openxmlformats.org/markup-compatibility/2006"
P14_NS = "http://schemas.microsoft.com/office/powerpoint/2010/main"
P159_NS = "http://schemas.microsoft.com/office/powerpoint/2015/09/main"

def inject_morph(slide, option: str = "byObject", duration_ms: int = 900) -> None:
    sld = slide._element
    for child in list(sld):
        if child.tag == f"{{{P_NS}}}transition":
            sld.remove(child)
        elif child.tag == f"{{{MC_NS}}}AlternateContent" and child.find(f".//{{{P159_NS}}}morph") is not None:
            sld.remove(child)

    spd = "fast" if duration_ms <= 600 else ("med" if duration_ms <= 1200 else "slow")
    xml = f"""
    <mc:AlternateContent xmlns:mc="{MC_NS}" xmlns:p="{P_NS}" xmlns:p159="{P159_NS}">
      <mc:Choice Requires="p159">
        <p:transition spd="{spd}" p14:dur="{duration_ms}" xmlns:p14="{P14_NS}">
          <p159:morph option="{option}"/>
        </p:transition>
      </mc:Choice>
      <mc:Fallback>
        <p:transition spd="{spd}"><p:fade/></p:transition>
      </mc:Fallback>
    </mc:AlternateContent>
    """.strip()
    ac_el = etree.fromstring(xml)
    clr = sld.find(f"{{{P_NS}}}clrMapOvr")
    idx = (list(sld).index(clr) + 1) if clr is not None else len(sld)
    sld.insert(idx, ac_el)
```

---

## 10. Bonus Morph Archetypes, Diagnostics & Anti-Glitch Rules

- **The 6 Core Morph Mechanics (*Mix Slides*):**
  1. **Move / Position** · 2. **Stretch** (drag rectangle top-middle handle to build bar charts!) · 3. **Scale Carousel** (center icon enlarged, outer icons off-canvas) · 4. **Rotate** · 5. **SVG Color Shift** (`Shape Fill` on converted SVG map countries!) · 6. **Descending-Distance Staggered Text** (split paragraphs into separate line boxes placed off-canvas at descending distances!).
- **5 Signature Morph Archetypes (*Slides by Sander*):** Animated Cards (stack → fan out) · Animated Tabs (left rail → expanded columns → collapse) · Non-Linear Image Highlights · Multi-Layer Parallax · **Full-Deck Continuous Theme Morph** (keep one anchor object like a plane gliding across every slide — use a clean **buffer duplicate slide** with `Transition: None` to reset its side without awkward mid-screen jumps!).
- **Product / Burger Fan-Out Reveal:** Stack rotated ingredient PNGs hidden behind the hero object on Slide 1; fan them outward around center on Slide 2 with white-stroked oversized background text (`Transparency = 0` on Slide 1).
- **Shrinking-Circle Callout Zoom:** Draw a circle over a target metric on Slide 2; duplicate backward to Slide 1, zoom out (`Ctrl+Scroll Wheel`), **`Shift`-scale the circle larger than the entire slide** so it shrinks smoothly down onto the target KPI under `Morph`!
- **Seamless Reverse Playback:** Pressing **Previous / Back** during Slide Show plays every Morph transition cleanly in reverse — zero extra Motion Paths needed!
- **Off-Slide `100%` Transparency Text Slide-In:** Copy Slide 2's text onto Slide 1 slightly off-canvas with **`Transparency: 100%`** for silky fade+glide entry alongside 3D Morphs.
- **Anti-Glitch Rules:**
  - **Shape-Crop Consistency:** Never swap a sharp rectangle for a rounded rectangle across slides — keep the *same* image/shape and use **`Picture Format > Crop > Crop to Shape`**!
  - **Consistent Grouping & Layer Order:** Never group items (`Ctrl+G`) on Slide 2 while leaving them ungrouped on Slide 1.
  - **Video Pause Gotcha:** Looping background videos **pause briefly during a Morph transition** and resume once Morph finishes.
  - **Selection Pane Lock/Hide Toggles:** Lock finished base layers and hide clutter layers while staging off-canvas Morph pairs.
  - **Morph Options Check:** Always pick `byObject` or `byWord` for **RTL cursive / Indic / Thai** scripts — **never** `byChar`!

---

<!-- ARCHIVED_FULL_SKILL_DETAILS_V7 -->
## Quick Reference Appendix (Archived Verbatim from `SKILL.md`)

# PowerPoint Morph Transition Mastery

Replace jarring slide cuts with effortless cinematic motion using **Morph** (`Transitions > Morph`) in PowerPoint 2019 / 2021 / Microsoft 365.

Read [morph-rules-and-choreography.md](./morph-rules-and-choreography.md) for full step-by-step builds: Crop-Expand handle rules, rotating wheel geometry, Liquid-Wave Sidebar (`Edit Points`), Accordion Sliding Folder Tabs, Interlocking Z-Order Sliding Drawers, and the schema-valid OOXML `<mc:AlternateContent>` snippet.

---

## The 3 Official Morph Modes (`ST_TransitionMorphOption`)

Path: **`Transitions > Morph > Effect Options`**

| Mode | OOXML Value | Audience Sees | Typography Tip |
| --- | --- | --- | --- |
| **Objects** | `option="byObject"` | Smooth interpolation of position, size, rotation, crop, color & 3D angles | Always safe — default choice |
| **Words** | `option="byWord"` | Matching words glide cleanly into new headline layouts | Great for headline restructuring |
| **Characters** | `option="byChar"` | Individual letters reassemble into anagrams/new titles | Best for Latin/non-cursive display titles |

---

## The Golden `!!` Object-Matching Rule

1. Open **`Home > Select > Selection Pane`** (`Alt + F10`).
2. Rename the source object on **Slide A** starting with `!!` (e.g., `!!heroCard`).
3. Rename the *different* target object on **Slide B** with the **exact same literal string** (`!!heroCard`).
4. Enforce **strict `1:1` uniqueness** — never put two objects with the same `!!name` on the same slide.
5. Apply **`Transitions > Morph`** on **Slide B** (the destination slide — not Slide A!).

---

## Official Timing Benchmarks

| Effect | Duration | Start / Feel |
| --- | --- | --- |
| Snappy UI card morph | `0.50 – 0.80 s` | Crisp executive software feel |
| Standard presentation morph | `0.80 – 1.10 s` | Smooth, zero lag or boredom |
| Hero / 3D / Rotating Wheel | `1.00 – 1.50 s` | Cinematic focus shift |
| Dramatic spotlight / flip | `1.50 – 2.00 s` | Reserve for openers & dividers |

---

## Mechanical Morph Pattern Selector

| UI / Motion Pattern | Core Trick | Typical `!!` Names | Duration |
| --- | --- | --- | --- |
| **Liquid-Wave Sidebar** | `Edit Points` Bezier wave curves wrapped around active icon | `!!wave_rail`, `!!active_dot` | `0.70–0.90 s` |
| **Accordion Folder Tabs** | Offset vertical/horizontal tabs tucked behind front rail | `!!tab_1`..`!!tab_4` | `0.75–1.00 s` |
| **Interlocking Sliding Drawer** | Drawer panel sandwiched between back wall & cutout facade | `!!drawer_panel`, `!!drawer_pull` | `0.65–0.85 s` |
| **Rotating Timeline Wheel** | Grouped ring + nodes (`Ctrl + G`) counter-rotated `90°` / `45°` | `!!wheel_outer`, `!!wheel_inner` | `0.85–1.10 s` |
| **Object Spotlight** | Full grayscale photo + cropped color twin sliding lens | `!!spotlight_lens` | `0.80–1.00 s` |

---

## Official Microsoft References

- [Morph transition: Tips and tricks](https://support.microsoft.com/en-us/office/morph-transition-tips-and-tricks-bc7f48ff-f152-4ee8-9081-d3121788024f)
- [Use the Morph transition in PowerPoint](https://support.microsoft.com/office/use-the-morph-transition-in-powerpoint-8dd9c7bada-b74bc-4ff4-95a9-f5bf529f795e)

---

## ALWAYS DO / NEVER DO

### ALWAYS DO
- **ALWAYS** design **Slide B (Final State)** first, then press `Ctrl + D` backward to build Slide A.
- **ALWAYS** assign `!!` names *before* duplicating across a multi-slide sequence.
- **ALWAYS** move outgoing/incoming elements onto the gray off-canvas area (`Ctrl + Scroll Wheel` to zoom out).
- **ALWAYS** group (`Ctrl + G`) timeline rings + numbered nodes *before* rotating across slides.
- **ALWAYS** wrap `<p159:morph>` inside `<mc:AlternateContent>` with `<p:fade/>` fallback when generating OOXML.

### NEVER DO
- **NEVER** delete an element on Slide A instead of dragging it off-canvas — deleted objects merely fade instead of gliding.
- **NEVER** duplicate the same `!!name` twice on a single slide — breaks `1:1` matching.
- **NEVER** drag the **black crop handles** when shifting a frosted glass lens image — drag the inner picture instead.
- **NEVER** use **`Characters`** mode on cursive/ligature scripts — prefer `Objects` or `Words`.
- **NEVER** apply Morph only to the destination slide if you intend to navigate backward live during Q&A.

---

## Protocol & Verification Gate

Follow [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) for multilingual execution, 2-round intake (Fast-Track skip + Pre-Build Brief), and Anti-AI-Slop rules.

- **Intake focus:** Confirm (1) pattern (Hero expand, Fly-In ladder, Crop-Expand, Liquid-Wave Sidebar, Accordion Tabs, Sliding Drawer, Timeline Wheel, Spotlight), (2) canvas/panel/1-accent HEX, (3) language/Morph mode, (4) slide count/staging (design final state first), (5) duration (`0.50–0.80 s` UI, `0.80–1.10 s` std, `1.00–1.50 s` wheel) + bidirectional reverse Morph, (6) Desktop `!!` map vs. OOXML `<mc:AlternateContent><p159:morph/>` + `<p:fade/>`.
- **Script & RTL:** Keep `!!` IDs pure ASCII; **NEVER** use `byChar` on Arabic/Urdu/Persian or Indic conjuncts (use `byObject`/`byWord`; `byWord`/`byObject` for CJK). Mirror Sidebars to right, Tab spines right→left, Drawers inward from right, Wheels counter-clockwise.
- **Verify:** Strict `1:1` unique `!!name` per slide, outgoing/incoming shapes parked off-canvas (not deleted), Morph enabled on reverse Q&A slides, wheels grouped (`Ctrl+G`), `!!lens` images moved without dragging crop handles, live `Shift+F5` test. Handoff via [`powerpoint-studio-orchestrator`](../../powerpoint-studio-orchestrator/SKILL.md).


---

## Wave 3 Addendum — Verified Compound Morph Anchors (`v8.2`)

Cross-reference the full **20 Compound Transitions** and bespoke **A1–A6 Composition Primitives** inside [`COMPOUND_SCENES_AND_MOTION_ATLAS.md`](../../../docs/guides/COMPOUND_SCENES_AND_MOTION_ATLAS.md) and `ppt-compound-scenes-and-choreography-bank` (Skill #29).

| Verified Video ID | Creator | Technique Highlight |
| :--- | :--- | :--- |
| `[i40XEuJR5ac]` | — | Animated PowerPoint Morph Timeline (panoramic strip shift) |
| `[m7iQF8NofvE]` | Presentation Tutor | Cinematic 3D Plane Reveal Effect (continuous hero Morph) |
| `[0eas9rkqFC0]` | PRTN Slides | Netflix-Inspired PowerPoint (Morph + Slide Zoom UI) |
| `[_zfLowf97o8]` | — | Step-by-Step 3D Morph Transition Choreography |
| `[rd6IIUy_mUI]` | Gemo Edits | Morph Carousel Effect Animation |
| `[RJDpRUKwaNo]` | Slides by Sander | 5 Best Morph Transitions (2025 Edition) |
| `[d3M4vx-iFkM]` | Dream Liu | Cinematic Morph Camera Trick |
| `[R7OEfXxjd_0]` | Tiny Skills | Seamless Dark Morph + Group–Copy–Ungroup Stagger Trick |
| `[Uxv3HTHG1JQ]` | Mix Slides | Epic Newspaper Presentation with Morph |
| `[aQlTPUvVH5E]` | Luis Urrutia | Cinematic `3/4` Crop-Pan & Timeline `Morph → Zoom` |
| `[QZq3iaq7Q_8]` | decktator | Clickless Mouse-Over Pill Nav + Auto-Reset *(use `byObject`, never `byChar`, for Arabic!)* |
| `[NZWyn-APYRU]` | One Skill PPT | Click-Proof Looping Video BG + Section Zoom → Morph Handoff |

**Bespoke `v9.0` Workflow:** Run `python scripts/pptx_toolkit/idea_bank.py --synthesize --topic "<topic>" --slides N` to pull from the 45 Morph-mapped bank ideas, declare `morph_group_id` in `blueprint.json` (`blueprint_gate.py`), build `<p159:morph>` transitions from scratch via `scripts/pptx_toolkit/ooxml_primitives.py`, and validate with `anti_template_gate.py` + `office/validate.py --strict`. *(Never call deprecated `scene_composer.py` presets.)*
