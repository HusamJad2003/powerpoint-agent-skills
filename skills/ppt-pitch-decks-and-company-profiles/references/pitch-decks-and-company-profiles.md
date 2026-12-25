# Bespoke Pitch Decks, Company Profiles & MBB Empirical Benchmarks (`v9.0`)

> Empirical MBB benchmarks, consulting Panel Slide rules, bespoke blank-canvas narrative architecture, and connected Section Zoom hubs — **zero external template cloning or "Template OS"**.

---

## 1. Empirical Benchmarks from 1,000 McKinsey Slides

Distilled from analyzing **1,000 real consulting slides** (*Analyst Academy*):

| Metric | Verified Benchmark | Practical Rule for Pitch & Exec Decks |
| :--- | :---: | :--- |
| **Average Action Title length** | **`14` words** | Concise `2–3` line declarative conclusion — never a 2-word topic label |
| **Slides containing a chart** | **`71.4%`** (`~80%` incl. frameworks) | Lead arguments with visual proof, not walls of bullets |
| **Bar / Column share of charts** | **`40%`** (1 in 3 slides) | Default workhorse for comparisons & traction |
| **Line chart share** | **`15.9%`** | Default for trends & projections over time |
| **Waterfall chart share** | **`10.8%`** | Best for bridging revenue/EBIT/cash from Start → End |
| **Single-chart slide simplicity** | **`59%`** of chart slides (`42.9%` of all slides) | Prefer **1 dominant chart** (`~15%` use 2 charts) |
| **Charts with callout annotations** | **`72%`** | Point directly to the "so what?" spike/gap on the chart |

### Top 5 Consulting Slide Layouts
1. **Chart + Bullets Split** (**`18.7%`**): Dominant chart left (`65%`), synthesized takeaway bullets right (`35%`).
2. **Two-Column Comparison** (**`12.1%`**): Side-by-side contrast (As-Is vs. To-Be, Us vs. Competitors, Option A vs. B).
3. **Table Slide** (**`10.4%`**): Structured rows/icons on left, evidence columns right (`Ctrl+Shift+Drag` + `F4` spacing).
4. **Single-Chart Hero Slide:** Action Title top + 1 full-width chart + bottom source bar.
5. **Visual Framework / Process Slide:** Phases, maturity tiers, market map, or strategic pillars.

---

## 2. Action Title Synthesis & Multi-Panel Consulting Slides

### Real-World Consulting Action Title Patterns
| Firm | Weak Descriptive Lead-In | Strong Synthesized Action Title | Mechanism |
| :--- | :--- | :--- | :--- |
| **McKinsey** | *3-panel forecast* | *"The base case leads to a loss of **$33B** and a cumulative loss of **$238B** by 2020"* | Synthesizes multi-panel key totals |
| **Bain** | *Chinese luxury spend* | *"Total luxury spend by Mainland Chinese reached **212B RMB** in 2010; **60%** was spent outside Mainland China"* | Performs **derived mental math** (`60%`) not printed raw on chart |
| **Oliver Wyman** | *Overall travel distribution landscape* | *"The industry could reach complete disruption in the next 10 years as digital competitors enter"* | States **forward-looking strategic implication** |

### Panel Slides (Combining Multiple Datasets for One Insight)
When one Action Title requires 2–3 distinct proof charts side by side:
- **Same-Type Trio (*McKinsey Cloud Agility*):** 3 parallel panels (*Release Frequency*, *Time to Deploy*, *Time to Recover*) — fastest band consistently encoded in the **darkest color** across all 3 charts.
- **Mixed-Chart Trio (*BCG "Loose Dogs in Dallas"*):** Standard chart left + 100% stacked column middle + grouped column right — **strict color consistency** links the same category (`red` = intact dogs) across completely different chart types!
- **Bain Area Trio:** 3 parallel area charts where the Action Title synthesizes the combined trend delta.
- **Consistency Rule (*Firm Learning*):** Whenever recurring entities (regions, channels, competitors) repeat across multiple slides, keep them in the **exact same left-to-right / top-to-bottom order and exact same color** on every slide.

---

## 3. Bespoke Blank-Canvas Company Profile & Pitch Workflow (`v9.0`)

Build every Investor Pitch Deck and Company Profile **from scratch on a bare 16:9 blank canvas** — never by downloading or cloning external `.pptx` packs:

1. **Draft Word / Dot-Dash Storyline First:** Lock the 10–12 conclusion-first Action Titles before opening PowerPoint or writing code. Verify **Horizontal Flow** (reading titles 1→N tells the entire investment thesis).
2. **Extract Brand DNA & Synthesize `blueprint.json`:** Run `brand_dna.py <logo>` + `idea_bank.py --synthesize --topic "<pitch/profile>" --slides N --mode live --exclude-history` and validate `blueprint.json` via `blueprint_gate.py`.
3. **Assign Unswappable Visual Metaphors Per Beat:** Give Problem, Market, Product, Traction, Team, and The Ask **distinct A1 spatial topologies and visual modalities** (e.g., full-bleed photo hero → monumental stat spread → native spotlight chart → asymmetric product mockup → custom timeline/process rig → dark climax Ask). Never recycle identical 3-card or 2-column frames across sections.
4. **Build via `ooxml_primitives.py` & Enforce Hard QA:** Use Brand DNA Theme Color slots (`dk1/lt1/accent1`), lock one currency deck-wide, and pass `anti_template_gate.py` + `office/validate.py --strict`.

---

## 4. Investor Pitch Deck Signature Bespoke Patterns

### Pattern A: Full-Bleed Editorial Hero Photo Frame
1. Start from a bare `16:9` (`33.87 × 19.05 cm`) blank canvas (`Hide Background Graphics`).
2. Insert high-res hero photography cropped edge-to-edge with a calibrated directional contrast scrim (`40%→100%`, mirrored right→left for RTL) and oversized typographic Action Title (`48–72 pt`).

### Pattern B: Connected `Section Zoom` Investor Hub
1. Build 2-slide bespoke sections (`Market`, `Solution`, `Business Model`, `Traction`, `Ask`).
2. Add a full-bleed background photo on Home Slide with **`Animations > Grow/Shrink` (`110%`, `Smooth Start/End`, `Auto-Reverse`, `With Previous`)** for calm cinematic depth.
3. `Insert > Zoom > Section Zoom` → enable **`Zoom Background`** (transparent), **`Zoom Border > No Outline`**, and **`Return to Zoom`**.
4. Connect bubbles with **White `7 pt` dashed lines** — set **`Cap type: Round`**, **`Join type: Round`**, **`Dash type: Dashed`** (forms crisp pill-shaped dots!).
5. Optional invisible custom-icon Zoom trigger: export a transparent slide-sized rectangle as `.png` → select Zoom object → **`Zoom Tools > Change Image`**.

---

## 5. Vetted Palette, Photography & Vector Asset Sources (Zero Template Cloning!)

| Resource | Best Use | Practical Caution |
| :--- | :--- | :--- |
| **ColorHunt (`colorhunt.co`) / Coolors (`coolors.co`)** | Curated 4-color & 5-color palettes (when no logo exists) | Sample onto Brand DNA `theme.json`; enforce WCAG AA `>= 4.5:1` |
| **Pinterest** | Visual art-direction inspiration (`"editorial design [topic]"`) | Extract mood/typography cues — never copy generic card templates |
| **Unsplash / Pexels / Freepik** | Free high-res editorial photography | Verify license/attribution & crop cleanly to `16:9` |
| **`duotone.shapefactory.co`** | Consistent brand-tinted duotone photos | Great for unifying mixed team/product photography |
| **`vectorlogo.com`** | Clean SVG corporate/brand logos | `Graphics Format > Convert to Shape` to remove white backing |

*(Reminder: Use `1` **dominant color** + `1` **contrast accent** + neutral grays — never assign a random rainbow hue to every column or pillar!)*

---

## 6. Quick Archetype Arcs & `v9.0` Verification Gate

- **12-Slide Investor Pitch Arc:** Cover → Hook / One-Liner → Problem (Complication) → Solution / Product → Why Now → Market Size (TAM/SAM/SOM) → Business Model → Traction & KPIs → Competition / Moat → Go-To-Market → Team → The Ask & Roadmap (+ Q&A Appendix).
- **10-Slide Company Profile Arc:** Cover → Who We Are (Mission/Vision) → By-the-Numbers Monumental KPI Spread → Core Capabilities → Methodology / Process → Flagship Case Studies → Client Proof & Testimonials → Leadership → Milestones Timeline → Contact & Next Steps.
- **ALWAYS DO:** Draft Dot-Dash storyline first; build every slide bespoke from `blueprint.json` + `ooxml_primitives.py`; use native bars/lines/waterfalls for traction; lock one currency (`$`/`€`/`£`/`SAR`/`AED`); mirror RTL flows right→left.
- **NEVER DO:** Clone external `.pptx`/`.potx` template packs or "Template OS" kits; stamp identical `add_chrome()` headers/footers across every slide; fabricate traction metrics or client logos; dump raw spreadsheets or rainbow pie charts on investor slides.
- **Verify:** Horizontal Flow (titles 1→N standalone thesis), `blueprint_gate.py`, `anti_template_gate.py`, `office/validate.py --strict`, `brand_dna.py --audit-pptx --strict`, and clickable links surviving PDF export. Pair with [`ppt-consulting-slides-and-scqa`](../../ppt-consulting-slides-and-scqa/SKILL.md), [`ppt-merge-shapes-and-image-masking`](../../ppt-merge-shapes-and-image-masking/SKILL.md), [`ppt-slide-zoom-and-website-navigation`](../../ppt-slide-zoom-and-website-navigation/SKILL.md), or [`ppt-presenter-delivery-and-speaker-notes`](../../ppt-presenter-delivery-and-speaker-notes/SKILL.md).
