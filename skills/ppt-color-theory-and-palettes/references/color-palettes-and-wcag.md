# Color Palettes, Harmonies, WCAG 2.2 Contrast & 12-Slot Theme XML

Deep craft reference for **`ppt-color-theory-and-palettes`**. Every Hex combination below is mathematically verified against **WCAG 2.2 relative luminance contrast** (`>= 4.5:1` AA, `>= 7.0:1` AAA body text).

---

## 1. The 60-30-10 Formula & Surface Polarity

Balance visual energy across every slide using area proportion rather than equal color weights:

| Role | Share | Where It Lives | Anti-Slop Guard |
| :--- | :---: | :--- | :--- |
| **Dominant / Canvas** | **60%** | Slide background, negative space, breathing margins | Default to **bright/light editorial surfaces** (`#FFFFFF`, `#F8FAFC`, `#FAF9F6`, `#F4F7F4`). Never default to dark navy or near-black canvases. |
| **Secondary / Structure** | **30%** | Cards, headers, structural bars, table headers, primary brand tint | Keep chroma restrained (`S <= 25%` for neutral structural layers) so text pops cleanly. |
| **Accent / Focal** | **10%** | Single key KPI callout, active chart series, CTA button, section marker | One focal accent per slide. If everything glows in accent color, nothing is emphasized. |

**Surface Polarity Rules:**
- **Bright / Light Editorial Default (90% of decks):** White, warm alabaster, cool mist, or soft sand canvases maximize daylight projector legibility, clean PDF printing, and calm executive reading.
- **Tinted Section Dividers:** Use a soft tinted surface (e.g., `#EFF6FF`, `#F0FDF4`, `#FAF7F2`) or one deliberate rich brand-color chapter slide for rhythm — returning to crisp light canvases for data and prose.
- **Explicit Dark Mode Only:** Use dark obsidian (`#141619` / `#18181B`) *only* when the user explicitly requests dark mode (e.g., evening keynote, cinema product launch). Never pair dark navy with glowing cyan/purple wireframe borders.

---

## 2. Six Color Harmony Systems (Exact HSL Angle Offsets)

Anchor all harmonies on one brand Hue **`H` (0°–360°)**, then tune Saturation (`S`) and Lightness (`L`) to hit WCAG contrast:

| Harmony | HSL Offsets from Base `H` | Visual Feel | Best Slide Use Case |
| :--- | :--- | :--- | :--- |
| **Monochromatic** | `H`, varying `L` (`15%..96%`) & `S` | Calm, authoritative, cohesive | McKinsey/BCG board decks, annual reports |
| **Analogous** | `H - 30°`, `H`, `H + 30°` | Fluid, editorial, harmonious | Healthcare, sustainability, education |
| **Complementary** | `H`, `H + 180°` | High tension, decisive contrast | Before/after comparisons, focal CTA vs. neutral base |
| **Split-Complementary** | `H`, `H + 150°`, `H + 210°` | Balanced energy, less harsh | Multi-category charts, product marketing |
| **Triadic** | `H`, `H + 120°`, `H + 240°` | Vibrant, playful, distinct | Training decks, 3-pillar frameworks (desaturate 2 roles!) |
| **Tetradic (Rectangle)** | `H`, `H + 60°`, `H + 180°`, `H + 240°` | Rich taxonomy | Complex roadmaps or 4-series dashboards (1 dominant + 3 muted) |

> **Golden Rule:** Never use raw `100%` saturation HSL wheel colors (`#FF0000`, `#00FF00`, `#0000FF`). Drop accent saturation to `65%–85%` and anchor lightness around `32%–48%` on light backgrounds.

---

## 3. Ten Ready-to-Use Verified Light/Editorial Hex Palettes

Every ratio below was computed via the exact WCAG 2.2 relative-luminance formula. All 10 palettes pass **AAA (`>= 8.87:1`)** for body text on canvas, **AA+ (`>= 6.68:1`)** for muted metadata, and **AA (`>= 4.52:1`)** for both accent-on-canvas *and* `#FFFFFF`-on-accent!

| # | Palette Name | Canvas (60%) | Surface / Card | Primary (30%) | Accent (10%) | Body Text | Muted Text | CR Txt/Bg | CR Mut/Bg | CR Pri/Bg | CR Acc/Bg | CR Wht/Acc |
| :-: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | **Corporate Navy + Amber** | `#F8FAFC` | `#FFFFFF` | `#1E3A5F` | `#B45309` | `#0F172A` | `#475569` | `17.06:1` | `7.24:1` | `10.99:1` | `4.80:1` | `5.02:1` |
| 2 | **Swiss Alabaster + Crimson** | `#FAF9F6` | `#FFFFFF` | `#18181B` | `#BE123C` | `#18181B` | `#52525B` | `16.83:1` | `7.34:1` | `16.83:1` | `5.97:1` | `6.29:1` |
| 3 | **Fintech Slate + Emerald** | `#F1F5F9` | `#FFFFFF` | `#0F172A` | `#047857` | `#0F172A` | `#475569` | `16.30:1` | `6.92:1` | `16.30:1` | `5.01:1` | `5.48:1` |
| 4 | **Healthcare Teal + Sand** | `#FAF7F2` | `#FFFFFF` | `#0F766E` | `#C2410C` | `#134E4A` | `#4B5563` | `8.87:1` | `7.07:1` | `5.12:1` | `4.85:1` | `5.18:1` |
| 5 | **AI/SaaS Cloud + Indigo** | `#F8FAFF` | `#FFFFFF` | `#312E81` | `#4F46E5` | `#1E1B4B` | `#475569` | `15.31:1` | `7.26:1` | `10.94:1` | `6.02:1` | `6.29:1` |
| 6 | **Education Cream + Coral** | `#FFFBF5` | `#FFFFFF` | `#1F2937` | `#C2410C` | `#1F2937` | `#57534E` | `14.24:1` | `7.40:1` | `14.24:1` | `5.02:1` | `5.18:1` |
| 7 | **Luxury Ivory + Champagne** | `#FAF8F5` | `#FFFFFF` | `#2C2A29` | `#926C15` | `#292524` | `#57534E` | `14.31:1` | `7.20:1` | `13.47:1` | `4.52:1` | `4.80:1` |
| 8 | **Sustainability Sage + Terracotta** | `#F4F7F4` | `#FFFFFF` | `#1E3F2B` | `#B44728` | `#1A2E22` | `#4B5B51` | `13.35:1` | `6.68:1` | `10.80:1` | `5.02:1` | `5.42:1` |
| 9 | **Energy Mist + Orange** | `#F4F8FB` | `#FFFFFF` | `#0C4A6E` | `#C2410C` | `#0F172A` | `#475569` | `16.72:1` | `7.10:1` | `8.86:1` | `4.85:1` | `5.18:1` |
| 10 | **Executive Gray + 1-Accent** | `#FFFFFF` | `#F4F5F7` | `#334155` | `#0F766E` | `#0F172A` | `#475569` | `17.85:1` | `7.58:1` | `10.35:1` | `5.47:1` | `5.47:1` |

*Recommended pairing:* Use `1px solid #E2E8F0` (cool palettes) or `#E7E2D9` (warm palettes) hairline borders on `#FFFFFF` cards over tinted canvases to achieve airy editorial depth without heavy drop shadows.

---

## 4. WCAG 2.2 Contrast Rules & Python Quick-Audit

| Content Category | AA Minimum | AAA Target | Notes |
| :--- | :---: | :---: | :--- |
| Normal body text (`< 18 pt` regular / `< 14 pt` bold) | **`4.5:1`** | **`7.0:1`** | Applies to footnotes, labels, table cells |
| Large text (`>= 18 pt` regular / `>= 14 pt` bold) | **`3.0:1`** | **`4.5:1`** | Applies to slide titles and KPI heroes |
| UI components, borders, chart series & focus rings | **`3.0:1`** | — | Non-text contrast against adjacent canvas |

**Relative Luminance Formula (sRGB IEC 61966-2-1):**
1. Convert each channel `R, G, B` to `[0, 1]`.
2. Linearize: `c_lin = c / 12.92` if `c <= 0.03928`, else `((c + 0.055) / 1.055) ** 2.4`.
3. `L = 0.2126 * R_lin + 0.7152 * G_lin + 0.0722 * B_lin`.
4. Contrast Ratio: `CR = (max(L1, L2) + 0.05) / (min(L1, L2) + 0.05)`.

```python
def wcag_contrast(hex_fg: str, hex_bg: str) -> tuple[float, str]:
    def lum(h: str) -> float:
        h = h.lstrip("#")
        lin = [
            (c / 12.92) if (c := int(h[i:i+2], 16) / 255) <= 0.03928
            else ((c + 0.055) / 1.055) ** 2.4
            for i in (0, 2, 4)
        ]
        return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]

    l1, l2 = sorted((lum(hex_fg), lum(hex_bg)), reverse=True)
    cr = round((l1 + 0.05) / (l2 + 0.05), 2)
    grade = "AAA" if cr >= 7.0 else "AA" if cr >= 4.5 else "AA-Large" if cr >= 3.0 else "FAIL"
    return cr, grade

print(wcag_contrast("#0F172A", "#F8FAFC"))  # (17.06, 'AAA')
print(wcag_contrast("#FFFFFF", "#B45309"))  # (5.02, 'AA')
```

---

## 5. Colorblind-Safe Data-Viz Palettes

Roughly `8%` of men and `0.5%` of women experience red-green color vision deficiency (Deuteranopia / Protanopia). Never rely solely on hue to separate series or status!

### Okabe-Ito 8-Color Qualitative Set
| Name | Hex | CR on `#FFFFFF` | Chart Role Note |
| :--- | :---: | :---: | :--- |
| **Black** | `#000000` | `21.00:1` | Benchmark / Total / Reference line |
| **Blue** | `#0072B2` | `5.19:1` | Primary bar/line series (safe for text too) |
| **Vermilion** | `#D55E00` | `3.87:1` | Highlight / negative variance (`>= 3:1` graphical) |
| **Bluish Green** | `#009E73` | `3.42:1` | Positive / target series (`>= 3:1` graphical) |
| **Reddish Purple** | `#CC79A7` | `3.06:1` | Secondary categorical series |
| **Sky Blue** | `#56B4E9` | `2.31:1` | Add dark `#0F172A` outline or direct data label |
| **Orange** | `#E69F00` | `2.25:1` | Add dark `#0F172A` outline or direct data label |
| **Yellow** | `#F0E442` | `1.32:1` | Never use alone on white — wrap with `#334155` stroke |

### Perceptually Uniform Sequential Ramps (Heatmaps / Maps / Density)
- **Viridis (5 stops):** `#440154` → `#3B528B` → `#21918C` → `#5EC962` → `#FDE725`
- **Cividis (5 stops — maximally colorblind-safe):** `#00204C` → `#414D6B` → `#7C7B78` → `#BCAF6F` → `#FFEA46`

### Semantic Status Alternatives (Replace Raw Red/Amber/Green)
- **Positive vs. Negative:** Deep Blue `#0072B2` vs. Vermilion `#D55E00` (always paired with `▲` / `▼` glyphs and `+` / `−` signs).
- **3-State Traffic Light:** Safe Teal `#0F766E` (`✓`) · Caution Amber `#B45309` (`!`) · Risk Crimson `#BE123C` (`✕`) — always add distinct shape icons so grayscale prints stay unambiguous.

---

## 6. Extracting Cohesive Palettes from Logos & Photos

1. **In-App PowerPoint Eyedropper:** `Shape Fill > Eyedropper` (or press `E` after opening color picker) to sample hero photo shadows, midtones, and highlights directly on the slide.
2. **Design Generators:** **Coolors** (`coolors.co` — lock 1 brand hex + hit Spacebar + built-in colorblindness simulator), **ColorHunt** (curated 4-stop editorial cards), **Adobe Color** (Extract Theme & Accessibility Tools conflict checker).
3. **Python `k-means` Extraction (No guesswork):**

```python
from PIL import Image
import numpy as np

def extract_palette(img_path: str, k: int = 5, seed: int = 42) -> list[str]:
    img = Image.open(img_path).convert("RGB").resize((160, 160))
    px = np.asarray(img, dtype=np.float32).reshape(-1, 3)
    rng = np.random.default_rng(seed)
    centers = px[rng.choice(len(px), size=k, replace=False)]
    for _ in range(12):
        dists = ((px[:, None, :] - centers[None, :, :]) ** 2).sum(axis=2)
        labels = dists.argmin(axis=1)
        centers = np.array([px[labels == i].mean(axis=0) if (labels == i).any() else centers[i] for i in range(k)])
    counts = np.bincount(labels, minlength=k)
    order = counts.argsort()[::-1]
    return [f"#{int(r):02X}{int(g):02X}{int(b):02X}" for r, g, b in centers[order]]

# Always audit extracted colors with wcag_contrast() before locking to theme1.xml!
```

---

## 7. Mapping Hex Codes to PowerPoint's 12-Slot Theme XML

Never hardcode rogue RGB colors inside individual shapes. Map your 60-30-10 palette directly into `ppt/theme/theme1.xml` (`<a:clrScheme>`) so changing brands takes one click (`Design > Variants > Colors > Customize Colors`):

| OOXML Slot | UI Label | Light/Editorial Mapping (Palette #1 Example) | Purpose |
| :--- | :--- | :---: | :--- |
| `<a:dk1>` | Text/Background – Dark 1 | `#0F172A` | Primary body text & slide titles |
| `<a:lt1>` | Text/Background – Light 1 | `#F8FAFC` | Slide canvas background (`60%`) |
| `<a:dk2>` | Text/Background – Dark 2 | `#1E3A5F` | Headers, dark accents, primary brand (`30%`) |
| `<a:lt2>` | Text/Background – Light 2 | `#E2E8F0` | Subtle card borders, dividers, zebra rows |
| `<a:accent1>` | Accent 1 | `#B45309` | Hero focal accent (`10%`), CTA, highlighted bar |
| `<a:accent2>` | Accent 2 | `#0072B2` | Chart Series 2 / secondary brand support |
| `<a:accent3>` | Accent 3 | `#047857` | Positive KPI / growth indicator |
| `<a:accent4>` | Accent 4 | `#475569` | Muted metadata / baseline neutral series |
| `<a:accent5>` | Accent 5 | `#6366F1` | Supporting categorical chart series |
| `<a:accent6>` | Accent 6 | `#94A3B8` | Inactive / comparison benchmark bars |
| `<a:hlink>` | Hyperlink | `#0369A1` | Clickable links (`>= 4.5:1` on canvas) |
| `<a:folHlink>` | Followed Hyperlink | `#0369A1` | Lock equal to `hlink` to prevent ugly purple drift |

```xml
<a:clrScheme name="Editorial Navy Amber">
  <a:dk1><a:srgbClr val="0F172A"/></a:dk1>
  <a:lt1><a:srgbClr val="F8FAFC"/></a:lt1>
  <a:dk2><a:srgbClr val="1E3A5F"/></a:dk2>
  <a:lt2><a:srgbClr val="E2E8F0"/></a:lt2>
  <a:accent1><a:srgbClr val="B45309"/></a:accent1>
  <a:accent2><a:srgbClr val="0072B2"/></a:accent2>
  <a:accent3><a:srgbClr val="047857"/></a:accent3>
  <a:accent4><a:srgbClr val="475569"/></a:accent4>
  <a:accent5><a:srgbClr val="6366F1"/></a:accent5>
  <a:accent6><a:srgbClr val="94A3B8"/></a:accent6>
  <a:hlink><a:srgbClr val="0369A1"/></a:hlink>
  <a:folHlink><a:srgbClr val="0369A1"/></a:folHlink>
</a:clrScheme>
```

> **Cross-Link:** Pair this palette system with `ppt-slide-master-and-brand-themes` to lock parent/child placeholders and `ppt-data-charts-and-infographics` for neutral-gray-plus-1-accent chart highlights.
