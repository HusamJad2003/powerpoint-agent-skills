# Brand DNA Audit, High-Impact Discovery & `v9.0` Zero-Template Blueprint Guide

Reference guide for **`powerpoint-studio-orchestrator` (`v9.0`)**. Replaces generic preset questionnaires and template cloning with **forensic Brand DNA inspection**, **5 high-impact art-director questions**, **8 context-adaptive sector architectures**, **`blueprint.json` A1–A6 bespoke synthesis**, and a **5-stage pro critique rubric**. Conduct this flow **in the user's own language** before routing to specialist skills.

---

## Step 0 — Silent Auto-Inference (Confirm in 1 Line, Never Waste Questions)

Before asking anything, silently infer safe baseline defaults from the prompt and assets:
- **Language & Script Direction:** Match the user's prompt language (`LTR`, `RTL`, `CJK`, `Indic`, or `BiDi`).
- **Canvas Ratio & Typography Safety:** `16:9` widescreen (`13.333" × 7.5"` / `LAYOUT_WIDE`) and script-appropriate font slots (`<a:latin>`, `<a:ea>`, `<a:cs>`).
- **Accessibility Floor:** WCAG 2.2 AA (`>= 4.5:1` body text, `>= 3.0:1` large text/UI), Western digits `0–9` unless localized requested.

Confirm in **one compact line** above your questions:
> *Auto-inferred defaults: [Arabic RTL / English LTR] · 16:9 widescreen · WCAG AA >= 4.5:1 · QA-safe font pairing · zero stock Office blue/orange. Correct me if any differ.*

---

## Step 1 — Logo & Brand Visual Language Audit (Vision + `brand_dna.py`)

**Never offer blind color presets when a brand asset, logo, website, or existing deck is provided.**

1. **Inspect visually** using `read_file` (image vision) on the logo and any reference slides/photos.
2. **Run deterministic extraction:**
   ```powershell
   python scripts/pptx_toolkit/brand_dna.py path/to/logo.png --name "Client Name" --out-theme theme.json --out-dna brand_dna.json
   ```
   *(Direct output `theme.json` plugs straight into `node scripts/pptx_toolkit/apply_theme.js deck.pptx theme.json`.)*
3. **Lock all 6 Logo Visual Language Traits** into the Creative Brief:

| # | Logo Visual Language Trait | How to Read & Translate Into Slide Design |
| :-: | :--- | :--- |
| **1** | **Geometry & Corners** | Combine vision inspection + `brand_dna.json -> geometry_hints` (`vision_inspection_required: true`). Match card/button corner radius to logo silhouette: **`sharp_architectural`** (`0–2 pt` crisp frames), **`balanced_corporate`** (`6 pt`), or **`organic_rounded`** (`12–16 pt` soft pills). |
| **2** | **Stroke Grammar** | Match icon/divider weight to logo strokes (`1.0 pt` hairline editorial, `1.25 pt` crisp corporate, `1.5–2.0 pt` geometric expressive). Keep uniform across the deck. |
| **3** | **Derived Hue-Tinted Color Architecture** | Never slap raw `#FFFFFF` + loud saturated logo bars. Use `brand_dna.json -> hue_tinted_surfaces` (`canvas_tint_4pct`, `card_surface_8pct`, `subtle_border_14pct`), 12-slot `theme.colors`, and `colorblind_safe_chart_ramp` for charts. |
| **4** | **Polarity, Clearspace & RTL Anchor** | Read `logo_metrics` (`is_dark_logo`, `recommended_canvas_polarity`, `aspect_ratio`, `placement_ltr`, `placement_rtl`). Dark logos live on light canvases; light/inverted logos live on dark canvases. Never stretch, squeeze, or mirror the logo itself. Respect `min_clearspace_in`. |
| **5** | **Logo-Derived Visual Motif** | Extract **one** subtle geometric fragment/angle/arc/shape cue from the logo mark to echo quietly on section dividers and watermarks (`Transparency 80–92%`) — **never** generic decorative edge stripes or title underlines. |
| **6** | **Typography Personality Match** | Pair display font personality with logo tone (editorial serif for heritage/luxury/clinical authority; geometric neo-grotesk for engineering/SaaS; calm humanist sans for education/NGO; proper `<a:cs>` Arabic pairing like `Cairo`/`IBM Plex Sans Arabic`). |

---

## Step 2 — 5 High-Impact Consultant / Art-Director Questions

Send **only these 5 questions** in one scannable message (skip immediately on *"use recommended defaults"* / Fast-Track):

1. **Final-5-Minute Decision & Toughest Skeptic:** *What exact decision, action, or feeling must happen in the final 5 minutes — and what is the toughest skeptic's #1 objection this deck must kill?*
2. **Logo / Brand Asset / Reference Vibe (+ Hated Cliché):** *Share your logo, brand guide, or 1–2 visual references (so I extract Brand DNA rather than guessing). Plus name **1 cliché** you hate and want banned from this deck.*
3. **Room Physics & Reading Mode:** *How will this deck actually be consumed? **Live spoken** (sparse headlines + big visuals), **silent pre-read** (self-contained executive argument), or **unattended booth/kiosk loop** (auto-advance Morph)?*
4. **Real Proof & Data Assets:** *What real numbers, Excel sheets, charts, photos, or case studies do we have? (Zero invented metrics — missing figures get marked clearly as `[data needed]`.)*
5. **1–2 Climax / Hero Moments:** *Which 1–2 slides deserve showstopping craft (3D/Morph reveal, dramatic before/after chart, interactive Zoom hub, or full-bleed hero frame) while the rest stay calm and scannable?*

---

## Step 3 — Context & Sector Adaptation Matrix (8 Real Contexts)

Adapt **narrative arc, visual language, density, motion physics, and banned clichés** to the domain — never reuse one cookie-cutter deck skeleton across industries:

| Sector / Context | Narrative Arc | Visual Language & Polarity | Density / Slide | Motion Physics | Banned Clichés |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Healthcare / Clinical** | Problem → Evidence → Safety/Efficacy → Protocol → Outcomes | Crisp clinical white (`+4%` cool tint), generous air, clean tabular numbers, serif/humanist authority | Low–Med (1 finding, clear CI/error bars) | Calm `Fade` / subtle `0.6s` `byObject` Morph | Blood-red alarmism, stock stethoscope clip art, busy drop shadows |
| **2. Engineering / EPC / Construction** | Scope → Constraints → Architecture/BOM → Schedule → Risk/QA | Sharp architectural (`0–2 pt` corners), blueprint hairline grids, isometric/CAD diagrams, Gantt bands | Med (structured specs + clean callouts) | Crisp linear glide / `byObject` `0.8s` technical pan | Cartoon hard-hats, rounded pastel toy cards, fake neon blueprints |
| **3. FinTech / SaaS Pitch** | Hook → Pain → Product Magic → Traction → Unit Econ → Ask | Bold product contrast (light content + dark climax), crisp UI mockups, sharp focal accent on metrics | Low (hero KPI + proof chart per slide) | Tight `0.5–0.7s` UI reveal / drawer Morph | Glowing purple AI brains, stock rocket ships, walls of buzzwords |
| **4. Corporate / Board Strategy** | **SCQA** → Executive Answer → 3 MECE Pillars → Options → Roadmap | Consulting white + Brand DNA tinted surfaces + Gray-plus-1-Accent charts, 14-word Action Titles | Med (pre-read friendly, tight data ink) | Restrained `Fade` or subtle `0.6s` chart build | Rainbow pie charts, decorative edge bars, title underlines |
| **5. Real Estate / Luxury / Hospitality** | Vision → Location/Context → Architecture → Amenity Experience → Yield | Warm stone/editorial light or intentional Obsidian dark, wide full-bleed photography, delicate serif display | Very Low (photo-led, generous margin) | Slow cinematic `1.0–1.4s` parallax/crossfade | Cluttered bullet grids over photos, loud primary badges, Arial boxes |
| **6. Education / Academic** | Context → Research Question → Method → Results → Discussion → Takeaways | High-legibility daylight paper, clear step progressions, annotated figures, APA/IEEE citations | Med–High (scannable hierarchy, exact labels) | Simple progressive `Appear` / `byObject` steps | Spinning/bouncing text, tiny 8pt footnote dumps, low-contrast pastel |
| **7. Government / NGO / Grant** | Mandate → Need Data → Theory of Change → Implementation → Impact/Budget | Accessible high-contrast light (WCAG AAA target), transparent KPIs, multilingual/RTL parity, auditability | Med (clarity over flash, source footnotes) | Minimal/static (print/PDF-ready) | Flashy gimmicks, unattributed stats, inaccessible color-only status |
| **8. Product / E-Commerce** | Desire Hook → Feature Stories → Social Proof → Comparison → Pricing/CTA | Vibrant product photography, clean bento cards, sharp pricing hierarchy, crisp icon rows | Low (visual hero + 3 crisp proof points) | Snappy `0.7–1.0s` 3D tilt/flip & product Morph | Cheap starburst badges, crowded multi-font flyers, stretched JPEGs |

---

## Step 4 — Pre-Build Bespoke `blueprint.json` & Storyboard Gate (`v9.0`)

Before generating any slide code or XML, run `idea_bank.py --synthesize --topic "<q>" --slides N --mode <live|preread|kiosk> [--rtl] [--exclude-history]` and lock a **bespoke `blueprint.json`** validated by `python scripts/pptx_toolkit/blueprint_gate.py blueprint.json`:
- **Zero Template Cloning / Zero Stamped Chrome:** Start from a bare `16:9` (`13.333" × 7.5"`) blank canvas with Brand DNA tokens only — NEVER clone `.pptx`/`.potx` templates, NEVER call `scene_composer.py` presets, and NEVER stamp an identical `add_chrome()` header/pill/footer wrapper onto every slide.
- **6 Orthogonal Primitive Axes (A1–A6):** Assign each slide bespoke `{A1 Spatial Topology, A2 Visual Focal Device, A3 Motion/OOXML, A4 Typography, A5 Data Form, A6 Surface/Lighting}`. **No two unrelated slides may share `(A1, A2)`**, no single primitive may appear `>2×` per 10 slides, and `synthesized_idea_ids` (2–3/slide) must span **`>=4` of the 7 creative categories**.
- **Unswappable Geometry & Morph Continuity:** Every slide must declare a concrete `content_metaphor` (never `"3 cards"`), a 1-sentence `unswappable_rationale`, and optional `morph_group_id` for deliberate multi-frame Morph pairs.

```markdown
### Confirmed Brand DNA & `blueprint.json` Brief
- **Brand & Source Assets:** [name · logo file inspected via read_file · `theme.json` + `brand_dna.json` generated]
- **6 Logo Traits:** Corners `[sharp/balanced/organic · Npt]` · Stroke `[Npt]` · Polarity `[light/dark]` · Surfaces `[#4% / #8% / #14%]` · Motif `[cue]` · Type Match `[display + body + ea/cs]`
- **Auto-Inferred Baseline:** [language · LTR/RTL · 16:9 · WCAG AA >= 4.5:1 · digits]
- **Decision & Skeptic:** [final-5-min outcome · #1 objection killed]
- **Room Physics & Sector:** [live / pre-read / kiosk · sector archetype · banned cliché]
- **Proof & Climax Slides:** [real data sources · 1–2 hero/climax slides]
- **Blueprint Gate:** `blueprint.json` validated via `blueprint_gate.py` (unique `(A1, A2)`, `>=4` idea categories, `.ppt_history.jsonl` checked)
- **Routed Skill Sequence:** [exact ordered ppt-* specialists + `ooxml_primitives.py` + Skill #28 toolkit QA]

| # | Action Title / Insight | A1 Topology + A2 Focal Device (Unique!) | Idea IDs | A3 Motion / Morph Group |
| :-: | :--- | :--- | :--- | :--- |
| 1 | [Cover title] | Full-Bleed Cutout + Text/Video-in-Mask | `ID-x, ID-y` | Calm intro |
| 2 | [Conclusion-first summary] | Asymmetric Editorial Split (30/70) + Monumental Stat | `ID-a, ID-b` | Climax / Anchor |
| 3 | [Proof point 1] | Architectural Band + Native Spotlight Chart | `ID-c, ID-d` | By-Series build |
| 4 | [Mechanism / flow] | Off-Canvas Panoramic Strip + Sculpted Vector | `ID-e, ID-f` | `morph_group_id: g1` |
```

---

## Step 5 — 5-Stage Pro Transformation & Cold-Eye Art-Director Critique

Execute these 5 stages before declaring any presentation complete:

1. **Structural & Story Audit:** Does every slide serve one clear insight? Are Action Titles conclusion-first (no trailing periods)? Does the deck kill the skeptic's #1 objection?
2. **Anti-Template & Layout Rhythm Audit:** Run:
   ```powershell
   python scripts/pptx_toolkit/anti_template_gate.py out.pptx --blueprint blueprint.json --record-history
   ```
   Confirm Spatial Jaccard/IoU `< 0.55` across unrelated slides, max `1` uniform N-card grid per deck, Bento `max_area/min_area >= 1.8`, zero stamped `add_chrome()` header/pill/footer repetition, intentional canvas polarity shifts, and `< 30%` cross-project history overlap.
3. **Brand DNA & Contrast Audit:** Run:
   ```powershell
   python scripts/pptx_toolkit/brand_dna.py --audit-pptx out.pptx --brand-dna brand_dna.json --strict
   ```
   Eliminate all rogue stock Office blue/orange (`4472C4`, `ED7D31`, `5B9BD5`, `A5A5A5`), theme drift, and `< 4.5:1` / `< 3.0:1` text-on-solid-fill defects.
4. **OOXML, Placeholder & RTL/Morph Audit:** Run:
   ```powershell
   python scripts/pptx_toolkit/slide_text.py out.pptx --check-placeholders
   python scripts/pptx_toolkit/office/validate.py out.pptx [--original src.pptx] --strict -v
   ```
5. **Cold-Eye Visual Render Critique:** Export thumbnails/keyframes via `thumbnail.py` (or `soffice.py` + `pdftoppm` / PowerPoint COM) and inspect every slide fresh as an external art director — checking clipping, wrap breaks, alignment drift, contrast, and cliché creep (no title accent lines, no decorative edge bars, no uniform rounded-rect card slop). Fix defects once and re-verify only modified slides.

---

## Downstream Handoff Instruction

When invoking any specialist skill after brief approval, attach the Confirmed Brand DNA Brief and `blueprint.json` and state:
> *"The Brand DNA Brief, 6 Logo Visual Language Traits, and validated `blueprint.json` are locked above. Skip duplicate discovery questions; inherit `theme.json` and `brand_dna.json` verbatim, build from a blank 16:9 canvas with `ooxml_primitives.py` (zero template cloning or `scene_composer.py` presets), and pass `anti_template_gate.py` + `office/validate.py --strict`."*
