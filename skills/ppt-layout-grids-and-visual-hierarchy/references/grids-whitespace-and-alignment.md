# Layout Grids, Bento Cards, Whitespace & Visual Hierarchy

Deep craft reference for **`ppt-layout-grids-and-visual-hierarchy`**. Exact geometry math for standard `16:9` widescreen canvases (`33.867 × 19.050 cm` / `13.333" × 7.500"`), modern Bento layouts, RTL-mirrored eye-tracking, and optical alignment.

---

## 1. Exact `16:9` Grid Math (`1.5 cm` Margin, `0.5 cm` Gutter)

- **Canvas:** `33.867 cm × 19.050 cm` (`13.333" × 7.500"`)
- **Outer Margin:** `1.50 cm` (`0.591"`) on all four edges (reserve bottom `0.9 cm` strip inside margin or footer band for page number & source)
- **Live Content Area:** `30.867 cm × 16.050 cm` (`12.152" × 6.319"`)

| Grid System | Gutter | Single Column Width (`cm`) | Single Column Width (`in`) | Typical Span Pattern |
| :--- | :---: | :---: | :---: | :--- |
| **12-Column (Tight)** | `0.40 cm` (`0.157"`) | `2.206 cm` | `0.868"` | Complex dashboards, Bento showcases |
| **12-Column (Standard)** | `0.50 cm` (`0.197"`) | **`2.114 cm`** | **`0.832"`** | Universal master grid (`4+8`, `3+3+3+3`, `6+6`) |
| **12-Column (Airy)** | `0.60 cm` (`0.236"`) | `2.022 cm` | `0.796"` | Editorial print decks, luxury keynotes |
| **6-Column** | `0.50 cm` (`0.197"`) | `4.728 cm` | `1.861"` | Timelines, KPI strips, icon rows |
| **4-Column** | `0.50 cm` (`0.197"`) | `7.342 cm` | `2.890"` | 4-pillar frameworks, quarterly cards |
| **3-Column** | `0.50 cm` (`0.197"`) | `9.956 cm` | `3.920"` | 3-card comparison, pricing tiers |
| **2-Column** | `0.50 cm` (`0.197"`) | `15.183 cm` | `5.978"` | Before/after, text + chart split |

**12-Column Span Quick Formula (`0.50 cm` gutter):** `span_width_cm = n * 2.114 + (n - 1) * 0.50`
- `3 cols = 7.34 cm (2.89")` · `4 cols = 9.96 cm (3.92")` · `5 cols = 12.57 cm (4.95")` · `6 cols = 15.18 cm (5.98")` · `7 cols = 17.80 cm (7.01")` · `8 cols = 20.41 cm (8.04")` · `12 cols = 30.87 cm (12.15")`.

---

## 2. Proportion Systems: Golden Ratio, Thirds & Asymmetric Splits

| System | Live-Width Split (`30.87 cm`) | Canvas Coordinates | Visual Dynamic |
| :--- | :--- | :--- | :--- |
| **Golden Ratio (`1 : 1.618`)** | Major **`19.08 cm`** (`7.51"`) · Minor **`11.79 cm`** (`4.64"`) | Drop focal anchor at `19.08 + 1.50` | Natural editorial harmony (chart + narrative rail) |
| **Rule of Thirds (`3×3`)** | X: `11.29 cm` (`4.44"`), `22.58 cm` (`8.89"`) | Y: `6.35 cm` (`2.50"`), `12.70 cm` (`5.00"`) | Place eyes, hero KPIs, or subject intersections on power points |
| **Asymmetric `40 / 60`** | **`12.35 cm`** (`4.86"`) · **`18.52 cm`** (`7.29"`) | ~5-col / 7-col | Punchy key-takeaway rail + wide visual/data canvas |
| **Asymmetric `33 / 67`** | **`10.29 cm`** (`4.05"`) · **`20.58 cm`** (`8.10"`) | 4-col / 8-col | Executive sidebar + large chart or product mockup |

> **Why Asymmetric Beats Symmetric (`v9.0` Guard):** Equal `50/50` splits and uniform 3-/4-column card grids feel templated immediately. Cap uniform N-card rows at **`<= 1` per entire deck** (`anti_template_gate.py` Gate 2) and alternate A1 topologies (`30/70` editorial split, full-bleed cutout, diagonal tension, broken-grid collage, monumental centerpiece, architectural band).

---

## 3. Starting Grid Reference Coordinates (`cm` Math — Never Copy as Fixed Templates)

> **v9.0 Anti-Template Rule:** Treat the coordinates below strictly as **proportion math references** inside `M = 1.50 cm`, `G = 0.50 cm` — never as copy-paste templates or stamped header/footer chrome across slides. Bento compositions must satisfy **`max_area / min_area >= 1.8`**; omit container boxes whenever whitespace and typography carry the hierarchy.

| # | Layout Archetype | Exact Box Coordinates (`x, y, w, h` in `cm`) | Best Content Fit |
| :-: | :--- | :--- | :--- |
| 1 | **Hero + 3 Metrics** | Hero card: `(1.50, 4.10, 30.87, 7.20)` · 3 KPIs: `x = 1.50 / 11.96 / 22.41`, `y = 11.80`, `w = 9.96, h = 5.25` | Opening insight, annual highlight |
| 2 | **2×2 Matrix** | Cols `x = 1.50 / 17.18` (`w = 15.18`) · Rows `y = 4.10 / 10.83` (`h = 6.22`) | SWOT, 2×2 prioritization, risk/impact |
| 3 | **3-Card Comparison** | `x = 1.50 / 11.96 / 22.41`, `y = 4.10`, `w = 9.96`, `h = 12.95` | Option A/B/C, pricing, 3 strategic pillars |
| 4 | **Big Stat + Chart** | KPI rail: `(1.50, 4.10, 9.96, 12.95)` · Chart: `(11.96, 4.10, 20.41, 12.95)` | Executive financial deep-dive |
| 5 | **Split Image / Text** | Full-bleed photo `(0, 0, 14.50, 19.05)` · Text `(16.50, 3.20, 15.87, 13.00)` | Case studies, editorial chapter openers |
| 6 | **Timeline Strip (5-Step)** | Horizontal axis `y = 10.20` · 5 nodes `w = 5.77`, `g = 0.50` (`x = 1.50, 7.77, 14.04, 20.31, 26.58`), alternate above/below | Roadmaps, project phases, history |
| 7 | **Bento 5-Tile Showcase** | Left Tall `(1.50, 4.10, 12.57, 12.95)` · Top-Mid `(14.57, 4.10, 8.65, 6.22)` · Top-Right `(23.72, 4.10, 8.65, 6.22)` · Bottom-Wide `(14.57, 10.83, 17.80, 6.22)` | Product features, capability summary |
| 8 | **Executive Summary Grid** | Top Banner `(1.50, 4.10, 30.87, 3.00)` · 4 vertical pillars `x = 1.50 / 9.34 / 17.18 / 25.03`, `y = 7.60`, `w = 7.34`, `h = 9.45` | Boardroom "answer first" overview |

*For Arabic/Hebrew RTL, mirror every `x` coordinate horizontally:* `x_rtl = 33.867 - x_ltr - w`.

---

## 4. Whitespace Budget & Five-Lever Visual Hierarchy

- **Whitespace Target:** Reserve **`>= 30%–40%`** of every slide canvas as open, unobstructed space (margins + gutters + breathing room inside cards). Empty space is *not* wasted — it is active framing that separates ideas and lowers cognitive load.
- **Density Ceiling:** **`<= 1` core message**, **`<= 60` prose words**, and **`<= 1` focal visual** per standard slide. Split dense slides into 2 crisp sequential slides instead of shrinking font below `12 pt`.

Control reading order in strict priority using **5 levers** (apply them in order before adding borders or decorative shapes!):

| Priority | Lever | Actionable Rule |
| :---: | :--- | :--- |
| **1** | **Size** | Title / Hero KPI should be **`>= 2.0×`** body copy (`>= 28 pt` vs `14 pt` body). |
| **2** | **Weight** | Pair `Bold`/`SemiBold` anchor words with `Regular` explanations (skip mid-weight ambiguity). |
| **3** | **Color & Contrast** | Reserve `Accent 1` for the single most important datum; mute supporting labels (`#475569` / `#64748B`). |
| **4** | **Proximity (Gestalt)** | Gap *inside* a group (`0.25 cm`) < Gap *between* groups (`0.8–1.2 cm`). Space replaces boxes! |
| **5** | **Isolation** | One lone KPI or sentence surrounded by `>= 50%` whitespace commands more attention than 10 bold badges. |

---

## 5. F-Pattern & Z-Pattern Eye-Tracking (LTR vs. RTL Mirrored)

| Reading Pattern | Best Slide Type | LTR Path (`en`, `fr`, `es`, `de`) | **RTL Mirrored Path (`ar`, `he`, `fa`, `ur`)** |
| :--- | :--- | :--- | :--- |
| **F-Pattern** | Text-heavy executive summaries, tables, research notes | Top-left headline scan → second-line scan → vertical left-edge skim of bold lead-ins | **Top-right headline scan → leftward second-line scan → vertical right-edge skim of bold lead-ins** |
| **Z-Pattern** | Visual covers, landing slides, hero KPI showcases | Top-left logo/title → top-right CTA/date → diagonal across hero visual → bottom-right closing anchor | **Top-right logo/title → top-left CTA/date → diagonal across hero visual → bottom-left closing anchor** |

**RTL Mirror Checklist:**
- Flip reading rails, step numbers (`1 → 2 → 3` runs **right → left**), and horizontal timelines.
- Flip directional arrows/chevrons (`→` becomes `←`). **Do NOT flip** clocks, play buttons, checkmarks, or brand logos.

---

## 6. Optical vs. Geometric Alignment

What mathematically centers in PowerPoint's bounding box often *looks* off-center to the human eye:

1. **Triangles & Play Icons:** Shift triangular play buttons **right by `+6%–10%` of icon width** (or left for RTL rewind) so visual mass centers inside circles.
2. **Rounded-Rect & Pill Padding:** Give pill badges **`2×` horizontal padding vs. vertical padding** (e.g., `0.25 cm` top/bottom, `0.50 cm` left/right) and disable auto-wrapping.
3. **Overshoot / Descenders:** Visually align circular KPI badges `1–2 px` higher when paired beside all-caps labels; check descenders (`g, y, p, ر, و`) don't clip bottom margins.
4. **Icon + Text Baselines:** Align icons to the **cap-height vertical center** of the first line of text (`Align Middle` against a single line, not a 3-line wrapped paragraph!).
5. **Fast Alignment Shortcuts:** Turn on `Smart Guides` (`Alt + F9` for Drawing Guides; `View > Guides`), then use `Shape Format > Align` (`Align Left/Center/Right`, `Distribute Horizontally/Vertically`).

---

## 7. Ten-Point Pre-Export Layout Clutter & Rhythm Audit

Run this checklist before delivering or exporting any deck:

- [ ] **1. Single Message Test:** Can a reader state the slide's takeaway in `<= 1` sentence after 3 seconds?
- [ ] **2. Whitespace Check:** Does `>= 30%` of the canvas remain open background (squint test)?
- [ ] **3. Word Count Check:** Is prose `<= 60 words` (excluding table cells/axis labels)?
- [ ] **4. Grid Snap Check:** Do left/right/top/bottom edges snap to the `1.5 cm` margin and `0.5 cm` gutters (no drifting `1–3 px` misalignments)?
- [ ] **5. Hierarchy Ratio:** Is the Action Title / Hero KPI `>= 2.0×` body text size?
- [ ] **6. Box-itis Removal:** Are unnecessary borders around simple bullet lists deleted in favor of proximity + subtle hairline rules?
- [ ] **7. Layout Rhythm:** Do no more than 2 consecutive slides share the exact same layout?
- [ ] **8. Optical Check:** Are play icons, pills, logos, and icon-text pairs optically balanced?
- [ ] **9. RTL / BiDi Integrity (if applicable):** Are F/Z flow, timelines, arrows, and rails mirrored right-to-left?
- [ ] **10. Slide Margin Safety:** Is zero content colliding with slide numbers, legal footers, or projector crop edges (`>= 1.5 cm` safe zone)?

> **Cross-Link:** Combine with `ppt-color-theory-and-palettes` for 60-30-10 surface polarity, `ppt-typography-and-font-pairing` for modular type scales, and `ppt-consulting-slides-and-scqa` for Pyramid Principle storylines.
