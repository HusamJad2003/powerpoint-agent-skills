# Brand DNA Theme Tokens, Tri-Slot Fonts & Slide Master Hygiene (`v9.0`)

> Every PowerPoint path follows official English Microsoft 365 Desktop commands (`Tab > Group > Command`) with its **Expected Visual Result**.
>
> **Zero-Template Mandate (`v9.0`):** Slide Master is strictly a **Brand DNA Token Container** (12-slot Theme Colors, tri-slot `<a:latin>/<a:ea>/<a:cs>` Theme Fonts, `16:9` slide dimensions, and optional subtle page number). **NEVER** build rigid `.potx` corporate templates with pre-baked 2/3-column card boxes, header bars, or repeated `add_chrome()` frames that force every slide into the same skeleton! Every slide's spatial layout is composed bespoke from a blank `16:9` canvas via `blueprint.json` + `ooxml_primitives.py`.

---

## 1. Lightweight Slide Master Setup (Tokens ONLY, Zero Layout Locks)

- **Click Path:** `View > Slide Master`
- **Fast Shortcut:** Hold **`Shift`** + click the **`Normal View`** icon at the bottom-right status bar.
- **Token-Only Architecture:**
  - **Top Parent Slide (Theme Slide Master):** Controls global **Theme Colors (12 slots)**, **Theme Fonts (`+Headings` / `+Body` across Latin/EA/CS)**, and optional subtle slide number.
  - **Blank Child Layout (Default for All New Bespoke Slides):** Keep a clean **Blank** layout with **zero** pre-baked header bars, logo boxes, card placeholders, or decorative stripes so every slide starts fresh from `blueprint.json` A1–A6 primitives.
  - **Suppress Background Graphics on Full-Bleed / Hero Slides:** Check `Slide Master > Background > Hide Background Graphics` whenever a slide uses full-bleed photography, dark climax polarity, or custom canvas geometry.
  - **Lock Clean Defaults:** Format a borderless default text box with your `+Body` theme font and right-click → **`Set as Default Text Box`** (avoid locking heavy colored card rectangles as default shapes).

- **Expected Visual Result:** Updating a single Theme Color or Theme Font token cascades across every bespoke slide, chart, and vector shape — while every slide retains total geometric freedom (zero repetitive template look).

---

## 2. 12-Slot Custom Theme Color Palette (Dynamic Brand Switching)

- **Click Path:** `Design > Variants (dropdown) > Colors > Customize Colors...`
  *(Also available under `Slide Master > Colors > Customize Colors...`)*

| Slot Group | Slots | Recommended Role |
| :--- | :--- | :--- |
| **Base Text / BG** | `Dark 1`, `Light 1`, `Dark 2`, `Light 2` | Keep high-contrast anchor colors (`#0B1220` / `#FFFFFF` or black/white) for instant readability |
| **Primary & Secondary Accents** | `Accent 1` – `Accent 6` | Brand HEX codes (build harmonies using Split Complementary or curated palettes). Put focal call-to-action color in **`Accent 1`** |
| **Interactive Links** | `Hyperlink`, `Followed Hyperlink` | **Copy `Hyperlink` HEX and paste into `Followed Hyperlink`** so clicked menu links keep identical brand color |

- **Critical Inheritance Rule:** Always assign fills, lines, and chart colors from the **Theme Colors** top row. Colors picked via *More Fill Colors* or *Recent Colors* break one-click theme switching.
- **Screen vs. Print:** Use **RGB** HEX values for digital/projector decks; verify contrast against **CMYK** print equivalents for physical handouts.
- **Expected Visual Result:** Editing a single HEX slot recolors shapes, headers, tables, SmartArt, and chart series across every slide simultaneously.

---

## 3. Custom Theme Font Pairings

- **Click Path:** `Slide Master > Fonts > Customize Fonts...`
- Always pick **`+Headings`** and **`+Body`** from the Theme Fonts section at the top of the font dropdown—never hardcode font families on individual slides.

| Context | Headings Font | Body Font | Notes |
| :--- | :--- | :--- | :--- |
| **Modern Windows / Executive** | `Segoe UI` (Bold) | `Segoe UI` (Regular) | Crisp cross-device clarity on Windows & Microsoft 365 |
| **Clean Tech / SaaS** | `Poppins` / `Avenir Next` | `Arial` / `Century Gothic` | Universally clean geometric legibility |
| **Editorial / Strategy** | `Bodoni Bold` / `Rockwell` | `Century Gothic` / `Franklin Gothic Book` | Strong serif-heading vs. clean sans-body contrast |
| **Luxury Display Subtitle** | `Engravers MT` / `TW Cen MT` | `Century Gothic` | Add **`Character Spacing: 20 pt`** or **`Very Loose`** |
| **Global Multi-Script Corporate** | `Dubai` (Bold) | `Dubai` (Regular) | Built into Office 2019/365; balanced glyph metrics |

---

## 4. Legacy Deck Cleanup, Slide Sorter & External Import Hygiene

*(Use ONLY when cleaning or re-skinning a user-supplied existing `.pptx` — never to clone external template packs for a new project.)*

1. **Structural Cleanup:** Switch to **`View > Slide Sorter`** to audit narrative flow and prune bloated slides, then return to `View > Normal`.
2. **Importing Legacy Slides Safely:** When pulling an exhibit from a user-supplied legacy deck, right-click the thumbnail pane and pick **`Use Destination Theme`** (prevents orphaned duplicate Slide Masters; avoid `Keep Source Formatting`).
3. **Purging Orphaned Masters:** Open `View > Slide Master` and delete any unused duplicate Masters left behind by legacy files.

---

## 5. Brand Governance, Grid Guides & Global Token Hygiene (`v9.0`)

- **Precision Visual Guides (Not Rigid Templates):** Use **`1.5 cm` outer safe margins** with **`12` vertical guide columns** (`View > Guides`) as an invisible optical alignment reference while varying A1 spatial topologies slide-by-slide. Set **`0 cm`** internal text box margins (`Format Shape > Text Options > Text Box`) for exact snapping.
- **Global Font Swap (Native):** `Home > Replace > Replace Fonts` replaces outdated font families across legacy decks in one click.
- **Brand Palette & Photography Harmony:** Extract exact tokens via `brand_dna.py <logo>` (or refine via Adobe Color / `coolors.co`). Use **`duotone.shapefactory.co`** for unified brand-tinted photography.
- **Arabic / RTL Hygiene:** Set explicit `rtl="1"` / `algn="r"` and `<a:cs>` complex-script fonts on bespoke text boxes; never inherit misaligned LTR default placeholders.
- **Security & Distribution:** Encrypt sensitive decks via `File > Info > Protect Presentation > Encrypt with Password`, or save playback-only decks as **`.ppsx`**.
- **830-Idea Bank Integration:** Query this skill's **166 mapped ideas** via `python scripts/pptx_toolkit/idea_bank.py --synthesize` to drive bespoke themes, polarity shifts, and brand-authentic craft.

---

## 6. Verification Gate (`v9.0`)

Follow [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md):
- **Tokens Only:** Confirm Slide Master defines 12-slot Theme Colors (`Hyperlink == Followed Hyperlink`), tri-slot fonts (`<a:latin>`, `<a:cs>`, `<a:ea>`), and zero pre-baked card/column/chrome boilerplate.
- **QA Gates:** Run `brand_dna.py --audit-pptx out.pptx --brand-dna brand_dna.json --strict`, `anti_template_gate.py out.pptx --blueprint blueprint.json`, and `office/validate.py out.pptx --strict -v`. Handoff via [`powerpoint-studio-orchestrator`](../../powerpoint-studio-orchestrator/SKILL.md).
