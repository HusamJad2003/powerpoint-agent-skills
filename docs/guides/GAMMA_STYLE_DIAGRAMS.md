# Gamma-Style Modern Visual Cards & Smart Diagrams (Native PowerPoint)

Build clean, fluid, **Gamma-inspired visual cards, KPI tiles, Bento grids, and editable vector smart diagrams** natively inside Microsoft PowerPoint (`16:9` widescreen: `13.333" × 7.5"`). Every recipe uses **editable native shapes** — zero dead PNG text, zero AI-slop dark-navy neon boxes, full Slide Master compatibility, and exact Arabic RTL mirroring.

---

## 1. Surface, Spacing & Contrast Tokens (`13.333" × 7.5"`)

| Token | Recommended Value | Notes / PowerPoint Equivalent |
| :--- | :--- | :--- |
| **Outer Safe Margin** | `0.60"` L/R · `0.55"` Top · `0.50"` Bottom | `12.133" × 6.45"` usable content zone |
| **Card Corner Radius** | **`12–16 pt`** | Rounded Rectangle (`adjustments[0] ≈ 0.06–0.09` on `2.5–3.8"` cards) |
| **Card Gutter / Gap** | **`0.22"–0.28"`** (`16–20 pt`) | Consistent horizontal & vertical rhythm |
| **Inner Card Padding** | **`0.28"–0.35"`** (`20–25 pt`) | Generous breathing room around text & badges |
| **Soft Elevation Shadow** | `#0F172A` @ **`8%` opacity**, Blur `16 pt`, Dist `5 pt`, Angle `90°` | Subtle lift — never muddy dark drop shadows |
| **Card Border** | `No Line` **or** hairline **`0.75 pt`** `#E2E8F0` | Never glowing cyan/purple borders |
| **Whitespace Floor** | **`>= 30%`** open canvas per slide | Keep `Brief` text density (1 headline + 2–3 short lines/card) |
| **Contrast Floor** | Body **`>= 4.5:1`** · Headings `>= 7:1` | Slate `#1E293B` body, `#475569` captions on white/pastel |

### 3 Cohesive Light & Editorial Palette Presets (Avoid Default Dark Navy)

| Preset | Canvas | Card Surface | Primary Ink | Accent | Soft Pastel Tints (KPI / Pills) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Swiss Crisp White** | `#F8FAFC` | `#FFFFFF` | `#0F172A` | `#2563EB` | `#EFF6FF` · `#ECFDF5` · `#FEF3C7` · `#FFF1F2` |
| **Warm Editorial Paper** | `#FBF9F5` | `#FFFFFF` | `#1C1917` | `#C2410C` | `#FFEDD5` · `#F5F5F4` · `#ECFDF5` · `#FEF9C3` |
| **Sage Studio Soft** | `#F3F6F4` | `#FFFFFF` | `#14261E` | `#0F766E` | `#CCFBF1` · `#E0F2FE` · `#FEF3C7` · `#F3E8FF` |

---

## 2. Seven Native Gamma-Style Layout & Smart Diagram Recipes

### Recipe A — Fluid Rounded Card Grid (2 / 3 / 4 Columns)
- **3-Column Geometry (`12.133"` width, `0.24"` gap):** 3 rounded cards (`3.884" W × 4.10" H`, `14 pt` radius).
- **Anatomy:** Tiny circular icon chip (`0.48"`) tinted with soft pastel fill + bold title (`15–17 pt`) + 2–3 tight lines (`11.5–13 pt`) + optional `4 pt` top accent bar (or top-corner pill tag `01` / `Phase 1`).
- **Motion Tip:** Duplicate slide, shift target card `y - 0.10"` + crisp `1.5 pt` accent outline, apply `Transitions > Morph` (`0.70 s`) with `!!card_01..03`.

### Recipe B — Split `40/60` Editorial Visual Card
- **Geometry:** Left text rail **`4.85"`** (40%) + `0.25"` gap + right visual canvas **`7.03"`** (60%) — full `5.0"` height.
- **Visual Treatment:** Place photo, native chart, or diagram inside a `16 pt` Rounded Rectangle (`Picture Format > Crop > Crop to Shape > Rounded Rectangle` OR `Merge Shapes > Intersect`) so sharp photo corners never break card softness.
- **Use:** Case studies, product features, executive takeaways with 1 hero metric + 2 bullet points.

### Recipe C — Pastel-Tinted KPI Hero Tiles
- **Geometry:** 3 or 4 equal horizontal tiles (`2.85" W × 1.75" H`, `14 pt` radius, `0.24"` gap).
- **Fill:** Zero harsh borders — solid soft pastel fill (`#EFF6FF`, `#ECFDF5`, `#FEF3C7`, `#FFF1F2`).
- **Typography Hierarchy:** Uppercase label `10 pt` (`#475569`, tracked) → Hero KPI `36–44 pt` Bold (`#0F172A`, tabular numerals) → Pill delta badge `↑ +18% YoY` (`10 pt` bold inside matching darker tint pill).

### Recipe D — Horizontal Icon-Anchored Process Ribbon
- **Geometry:** 4 or 5 equal nodes (`2.20"–2.85" W × 2.30" H`) anchored on a centered `2 pt` horizontal hairline (`#CBD5E1`).
- **Node Detail:** Overlapping `0.56"` solid-accent circle icon badge straddling the top edge of each white rounded card (`Bring to Front`), numbered `01`–`05`, crisp 3–5 word title, max 12-word description.
- **Motion Tip:** Line `Wipe (From Left)` `0.45 s` (RTL: `From Right`), nodes `Fade` + subtle `Float In` staggered `0.12 s`.

### Recipe E — Bento Stat Mosaic (Asymmetric `12-Column` Feel)
- **Unit Width:** `col = 0.81"` (`0.22"` gap). Example `5-tile` executive overview (`5.20"` total height):
  1. Left tall hero (`5 cols = 4.93" W × 5.20" H`): Primary insight + mini chart or photo.
  2. Top-mid stat (`4 cols = 3.90" W × 2.48" H`): Pastel KPI tile.
  3. Top-right stat (`3 cols = 2.86" W × 2.48" H`): Accent dark/saturated hero tile (max 1 per slide!).
  4. Bottom-wide strip (`7 cols + gap = 6.98" W × 2.50" H`): Horizontal progress bars or customer quote card.

### Recipe F — 6 Editable Vector Smart Diagrams (Zero Raster AI Text)
| Diagram | Native Construction Recipe | Highlight Rule |
| :--- | :--- | :--- |
| **Flowchart** | Rounded-rect steps (`10 pt` radius) + Diamond decision node + `Elbow Arrow Connectors` (`1.5 pt` `#94A3B8`) | Accent fill on happy-path / active step only |
| **Pyramid** | Large Triangle + horizontal cutter lines → `Shape Format > Merge Shapes > Fragment` (delete dividers) | Deepest accent at apex; tint step lighter per tier down |
| **Cycle** | `Hollow Circle` + thin radial rectangles → `Subtract`, **or** `SmartArt > Cycle` → `Ctrl+Shift+G` ×2 | Keep 4–6 segments max; `Ctrl+G` icon with each arc |
| **Funnel** | 4–5 centered shrinking trapezoids (`0.08"` white gap between tiers) + right-aligned `%` conversion pills | Monotone hue gradient from top to bottom |
| **Hub-and-Spoke** | Central circle (`1.80"`, accent fill, white icon/label) + 4–6 satellite white rounded cards + straight `1 pt` connectors | Send connectors `Send to Back` cleanly behind circles |
| **Comparison Matrix** | Clean horizontal zebra bands (`#FFFFFF` / `#F8FAFC`), hairline dividers only (no vertical grid!), `✓` / `—` pills | Tint recommended column `#EFF6FF` + `1.5 pt` top badge |

---

## 3. Exact Arabic RTL Mirroring Rules

1. **Horizontal Coordinate Mirror Formula:** For every card, icon, badge, and connector on a `16:9` slide:
   `x_rtl = 13.333 - x_ltr - shape_width`
2. **Swap Split & Bento Polarity:** In Split `40/60`, place text rail on the **right** (`4.85"`) and visual card on the **left** (`7.03"`). In Bento mosaics, anchor the tall hero tile on the **right**.
3. **Process Ribbon, Funnel & Flow Direction:** Step `01` starts on the **right** and progresses **right → left**; flip chevron/arrow directions (`From Right` wipes); place funnel conversion pills on the **left** edge of tiers.
4. **Directional vs. Neutral Icons:** Flip arrows, next/back buttons, and horizontal progress bars. Do **not** mirror clocks, logos, checkmarks (`✓`), or symmetrical gauges.
5. **Typography & Shaping:** Set `rtl="1"` and `algn="r"` on `<a:pPr>`, populate `<a:cs>` (`Dubai`, `IBM Plex Sans Arabic`, `Cairo`, or `Segoe UI`), isolate embedded English/KPI/code tokens with `LRI`/`PDI` (`U+2066`/`U+2069`), and **NEVER** use `Morph: Characters` (`byChar`) on connected cursive scripts.

---

## 4. Minimal `python-pptx` Helper (Rounded Card + Hairline + RTL Mirror)

```python
from pptx.util import Inches, Pt
from pptx.enum.shapes import MSO_SHAPE
from pptx.dml.color import RGBColor

def add_gamma_card(slide, x, y, w, h, fill="#FFFFFF", line="#E2E8F0", radius=0.07, rtl=False, sw=13.333):
    pos_x = (sw - x - w) if rtl else x
    shp = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(pos_x), Inches(y), Inches(w), Inches(h))
    shp.adjustments[0] = radius  # ~12-16 pt depending on card height
    shp.fill.solid(); shp.fill.fore_color.rgb = RGBColor.from_string(fill.lstrip("#"))
    if line:
        shp.line.color.rgb = RGBColor.from_string(line.lstrip("#")); shp.line.width = Pt(0.75)
    else:
        shp.line.fill.background()
    shp.shadow.inherit = False  # optional OOXML: <a:outerShdw blurRad="203200" dist="63500" dir="5400000"><a:srgbClr val="0F172A"><a:alpha val="8000"/></a:srgbClr></a:outerShdw>
    return shp
```
