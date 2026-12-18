# Glassmorphism, Frosty Edge, Neumorphism & Lighting Recipes

> Every recipe lists **exact EN + AR Ribbon click paths**, **calibrated numeric specs**, **common traps**, and the **Expected Visual Result | النتيجة البصرية المتوقعة**.

---

## 1. Dynamic Glassmorphic Card (`Slide Background Fill` Method)

Produces a frosted-glass UI container over vivid photography—moving or Morphing the card **automatically updates** the blurred image inside it.

### Step-by-Step Recipe
1. **Lock Hero Background (`16:9`):** Insert background photo → `Picture Format > Crop > Aspect Ratio > 16:9 | تنسيق الصورة > قص > نسبة العرض إلى الارتفاع > 16:9`. Fill the entire slide.
2. **Generate Blurred Twin:** Press `Ctrl+D` to duplicate the photo and drag it briefly aside.
   - Apply blur: `Picture Format > Artistic Effects > Blur | تأثيرات فنية > تمويه`.
   - Open `Format Picture > Effects > Artistic Effects` → set **`Radius: 30–100`** (`40` for crisp frosted glass; `100` for smooth dreamy bokeh).
   - *(Optional brighter milky frost)*: Adjust `Format Picture > Corrections > Brightness` slightly upward (`+10%` to `+20%`) before copying.
3. **Bake Blur into Slide Background:**
   - Press **`Ctrl+X`** to cut the blurred photo (so zero blurred copy stays on the canvas).
   - Right-click empty slide canvas → `Format Background > Fill > Picture or texture fill > Clipboard | تنسيق الخلفية > تعبئة صورة أو مادة > الحافظة`.
4. **Restore Sharp Foreground:** Center the original sharp `16:9` photo flush across the slide.
5. **Create Translucent Glass Shape:**
   - Insert `Rounded Rectangle` (`Insert > Shapes > Rounded Rectangle`, e.g., `7 cm × 7 cm` or KPI card dimensions).
   - Set `Shape Outline > No Outline`.
   - Set `Format Shape > Fill > Slide background fill | تعبئة خلفية الشريحة`.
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
   `Shape Format > Merge Shapes > Intersect | تنسيق الشكل > دمج الأشكال > تقاطع`
7. Add icy rim: `Effects > Shadow > Inner` (White) + `Line: 1 pt White, 20% transparency`.
8. Open `Selection Pane` (`Alt+F10`) and rename the lens **`!!lens1`**.
9. Duplicate slide (`Ctrl+D`). On Slide 2, click `Picture Format > Crop`, and drag the **inner lens circle** (NOT the black crop handles!) to a new position. Apply `Transitions > Morph`.
- **Expected Visual Result:** A sleek circular frosted magnifying lens glides across oversized typography, blurring whatever letters pass underneath.

---

## 3. Neumorphic Soft-UI Cards & Ambient Float (النيومورفيزم)

Creates raised, pillowy, monochromatic UI cards popular in modern dashboards and light/dark app showcases.

### Exact Lighting Construction
1. **Canvas Color:** Use a **soft off-white** (`#E8EEF5` / `#ECEFF4`) for light Neumorphism, or **deep matte slate** (`#1E2430`) for dark Neumorphism—*never* pure `#FFFFFF` or `#000000` (highlights/shadows disappear!).
2. **Card Fill:** Match the **exact canvas hex color** (or shift `+2%` lighter), `No Outline`, generous corner radius.
3. **Dual Opposing Soft Shadows (The Secret!):**
   - **Lower Layer (Dark Shadow — Bottom Right):** Color `#B8C4D4` (light mode) or `#0D1117` (dark mode), `Angle: 45°`, `Distance: 8–12 pt`, `Blur: 18–24 pt`, `Transparency: 40–55%`.
   - **Duplicate Card Behind (Light Highlight — Top Left):** Exact same shape stacked flush behind, with `Outer Shadow` Color **`#FFFFFF`** (light mode) or `#2D3748` (dark mode), `Angle: 225°`, `Distance: 8–12 pt`, `Blur: 18–24 pt`, `Transparency: 0–20%`.
   - Group both layers + content (`Ctrl+G`).
4. **Optional Subtle Floating Loop:**
   - Apply `Animations > Motion Paths > Lines` (`Direction: Down`, shorten red endpoint dot for gentle travel).
   - Set `Start: With Previous`, `Duration: 2.00 s`, `Effect Options > Smooth Start: 1.00 s`, `Smooth End: 1.00 s`, **`Auto-reverse: Checked`**, `Timing > Repeat: Until End of Slide`.
   - Double-click **`Animation Painter`** to stamp onto adjacent cards, staggering **`Delay`**: `0.2 s`, `0.4 s`, `0.8 s`.
- **Expected Visual Result:** Soft sculpted cards appear extruded smoothly out of the canvas and breathe gently up and down in staggered wave rhythm.

---

## 4. Calibrated Shadows, Dark Scrims & Gradient Overlays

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
- Select any photo → `Picture Format > Transparency | تنسيق الصورة > الشفافية` → adjust directly from **`0%` to `95%`** for delicate watermarks, texture washes, or background fade layers.
