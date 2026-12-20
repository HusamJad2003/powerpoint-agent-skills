# Master Layouts, 12-Slot Theme Color Tokens & Typography

> Every PowerPoint path follows official English Microsoft 365 Desktop commands (`Tab > Group > Command`) with its **Expected Visual Result**.

---

## 1. Parent vs. Child Slide Master Hierarchy

- **Click Path:** `View > Slide Master`
- **Fast Shortcut:** Hold **`Shift`** + click the **`Normal View`** icon at the bottom-right status bar.
- **Hierarchy Structure:**
  - **Top Parent Slide (Theme Slide Master):** One large thumbnail at the very top. Controls global fonts, theme colors, repeating logos, background bands, slide numbers, and legal footers across **all** child layouts.
  - **Child Layout Masters:** Indented thumbnails underneath (Title Slide, Section Header, Content + 2 Columns, Title Only, Blank, Custom). Control layout-specific placeholder positions.

### Step-by-Step Corporate Template Setup
1. Select the **top parent thumbnail**.
2. Open `Slide Master > Master Layout` and verify all **5 core placeholders** remain enabled: **Title**, **Text**, **Date**, **Slide Number**, and **Footer**.
   - *Why:* Deleting Date/Footer on the parent master breaks font inheritance and triggers layout conflicts when merging decks.
3. Insert your brand logo, subtle header accent line, or repeating background texture on the parent slide, then right-click → **`Send to Back`**.
4. Insert dynamic slide numbers & disclaimers via `Insert > Slide Number` → check **`Footer`** and **`Slide number`** → `Apply to All`.
5. **Suppress Global Graphics on Cover / Divider Slides:** Select the Title Slide child layout and check:
   `Slide Master > Background > Hide Background Graphics`
   *(Tip: If a master Home button disappears on a specific layout, uncheck this box.)*
6. **Lock Brand Defaults:**
   - Draw a rectangle → apply Accent 1 fill + `Shape Outline > No Outline` → right-click → **`Set as Default Shape`**.
   - Format a text box with your body font, size, and color → right-click → **`Set as Default Text Box`**.
7. **Create Reusable Child Layouts:**
   - Right-click a layout → **`Duplicate Layout`** → **`Rename Layout`** (e.g., `Executive Action + 2 Charts`).
   - Add editable slots via `Slide Master > Insert Placeholder` (`Content`, `Text`, `Picture`, `Chart`, `Table`).
   - **Impact Display Title Formula:** For hero/divider layouts, set title placeholders to `60–96 pt`, `Line Spacing: Multiple 0.8`, and **`Align Text > Bottom`** so multi-line titles expand upward cleanly without colliding with body blocks.
   - Delete unused default layouts so teammates only see approved options.
8. **Exit & Reset:** Click `Slide Master > Close Master View`. On normal slides, apply layouts via `Home > Layout` or repair shifted boxes via `Home > Reset`.

- **Expected Visual Result:** Consistent pixel-locked brand framing, crisp placeholders that accept text/photos in one click, and lightweight file size even in 60-slide decks.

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

## 4. Template Reuse, Slide Sorter & External Import Hygiene

1. **Structural Cleanup:** Switch to **`View > Slide Sorter`** to view the entire deck at once—delete filler slides and drag sections into clean narrative flow, then return to `View > Normal`.
2. **Replacing Photos in Templates:** Drag images directly onto Picture Placeholders (or click the center icon). Fine-tune framing with `Picture Format > Crop`.
3. **Importing Slides Safely:** When pasting slides copied from an external deck, right-click the thumbnail pane and pick:
   - **`Use Destination Theme`** *(Preferred)*: Automatically maps incoming colors/fonts to your master and prevents duplicate Slide Masters.
   - **`Keep Source Formatting`** *(Avoid unless necessary)*: Spawns an extra Slide Master inside your file, bloating size and polluting color pickers.
4. **Built-In Icon Libraries:** Check template tail slides for cohesive icon packs—recolor imported SVG icons to a single neutral/white tone for instant harmony.
5. **Convert Existing Slide to Master Template:** Strip sample text off a reference slide first → `Ctrl+A` → `Ctrl+C` → open `View > Slide Master` → select **top parent Master Slide** → **Paste** shapes/backgrounds globally before adding clean `Insert Placeholder` zones.
6. **Deleting In-Use Default Layouts:** PowerPoint blocks deleting any layout currently used by a slide — close Master View, switch or delete the slide using it, return to `View > Slide Master`, then delete unneeded layouts. Disable Slide Numbers on Cover/Blank layouts via `Insert > Header & Footer` (uncheck `Slide number` → `Apply` to that layout).

---

## 5. Advanced Governance: Template OS, Grid Systems & Master Motion

- **Template OS Architecture (`.pptx` / `.pptm`):** Organize master production files into 3 PowerPoint **Sections** (`Home > Section > Add Section`):
  - **`Tools`** — precision layout grids, safe-margin overlays, color swatches, utility macros.
  - **`Components`** — pre-built cards, KPI strips, panel layouts, icon banks.
  - **`Animation Library`** — reusable `Animation Painter` donors for batch-applying waterfall delays.
- **Precision Margin & Column Grid:** Use **`1.5 cm` outer safe margins** with **`12` vertical columns** (e.g., via `View > Guides` or the **`BrightSlide`** add-in). Set **`0 cm`** internal text box margins (`Format Shape > Text Options > Text Box`) for exact guide snapping.
- **Slide-Master-Embedded Animations:** Apply transitions (`Transitions > Fade > Apply to All`) and subtle placeholder animations (e.g., `Fly In` on a Picture Placeholder border, or **bullet dimming**: `Fade (By 1st Level Paragraphs)` + **`After Animation`: light gray**) directly on child layouts so every new slide inherits motion automatically.
- **Corporate Design Audit Add-in (`Slideroom`):** Run **`Corporate Design Check`** → **`Replace Color`** / **`Replace Text`** to enforce approved brand tokens (e.g., `Space Grotesk`) across legacy decks.
- **Global Font Swap (Native):** `Home > Replace > Replace Fonts` replaces outdated font families across all slides in one click.
- **Additional Curated Font Pairings:** `Bahnschrift` / `Franklin Gothic Medium Condensed` (compact Action Titles) · `Tucson MT Rockwell` / `Rockwell` · `Constantia` / `Franklin Gothic Book` · `Space Grotesk`.
- **Palette Sourcing:** Build harmonious palettes via **Adobe Color** (Split Complementary), **`coolors.co`**, **`colorhunt.co`**, or **Pinterest** (`"presentation design [topic]"`) — paste swatch screenshot off-canvas for fast `Eyedropper` sampling. Use **`duotone.shapefactory.co`** for unified brand-tinted photography.
- **Arabic / RTL Placeholder Fix:** Default English template placeholders occasionally misalign in RTL decks — delete misaligned default boxes and insert fresh text boxes/shapes with explicit `rtl="1"` / right align.
- **Security & Distribution:** Encrypt sensitive master templates via `File > Info > Protect Presentation > Encrypt with Password`, or save playback-only decks as **`.ppsx`**.

---

<!-- ARCHIVED_FULL_SKILL_DETAILS_V7 -->
## Quick Reference Appendix (Archived Verbatim from `SKILL.md`)

# PowerPoint Slide Master & Brand Themes

Build reusable, brand-locked `.pptx` / `.potx` foundations where updating a color, font, logo, or layout **once** cascades automatically across every slide in the deck.

---

## When to Use This Skill
- Setting up a new corporate, client, or recurring presentation template from scratch.
- Rebranding an existing presentation in minutes using custom **12-slot Theme Colors** and **Theme Fonts**.
- Locking logos, legal disclaimers, slide numbers, and Home buttons across all layouts without bloating file size.
- Designing custom content and picture placeholder layouts for non-designers on your team.
- Importing slides from external templates safely without spawning duplicate Slide Masters.

---

## Reference Guide
- [Master Layouts, Theme Color Tokens & Typography Reference](./master-layouts-and-tokens.md) — Step-by-step parent vs. child master workflow, 12-slot theme color architecture, Hyperlink color lock, corporate font pairings, bold display placeholder math, Slide Sorter cleanup, and `Use Destination Theme` rules.

---

## Core Execution Workflow
1. **Open Slide Master:** `View > Slide Master` (Shortcut: **`Shift + Normal View icon`** in bottom-right status bar).
2. **Edit the Top Parent Master First:** Select the largest top thumbnail (Theme Slide Master) to apply global fonts, colors, logo, footer, and disclaimers—keeping all **5 core placeholders** intact (`Title`, `Text`, `Date`, `Footer`, `Slide Number`).
3. **Define 12-Slot Theme Colors:** `Slide Master > Colors > Customize Colors` → lock 4 Light/Dark base slots, populate `Accent 1–6` with brand HEX values, and copy `Hyperlink` HEX into `Followed Hyperlink`.
4. **Define Theme Fonts:** `Slide Master > Fonts > Customize Fonts` → bind `+Headings` and `+Body` (e.g., `Segoe UI` / `Poppins` / `Arial` for clean corporate decks, or `Dubai` for multi-script decks).
5. **Build Clean Child Layouts:** Duplicate layouts, add editable **`Insert Placeholder`** boxes (never static shapes!), check `Hide Background Graphics` on cover/divider layouts, rename clearly, and delete unused defaults.
6. **Lock Defaults & Apply:** Set `Set as Default Shape` and `Set as Default Text Box`, click `Close Master View`, and apply layouts via `Home > Layout` + `Home > Reset`.

---

## Expected Visual Result
Every slide shares pixel-identical margins, logo placement, slide numbers, and cohesive brand colors. Switching a single Theme Color or Font instantly re-skins shapes, charts, tables, and headers across the entire deck with zero manual reformatting.

---

## ALWAYS DO / NEVER DO

### ALWAYS DO
- **ALWAYS** apply global logos, footers, fonts, and colors on the **top-most parent Slide Master**, not on individual child layouts.
- **ALWAYS** preserve all 5 core placeholders (`Title`, `Text/Content`, `Date`, `Footer`, `Slide Number`) on the parent master to protect inheritance when merging decks.
- **ALWAYS** select colors from the **Theme Colors** top row (never `Recent Colors` / hardcoded RGB) so global theme switching cascades automatically.
- **ALWAYS** set `Hyperlink` and `Followed Hyperlink` to the same HEX code so clicked navigation buttons never turn purple.
- **ALWAYS** paste external slides using **`Use Destination Theme`** to avoid duplicate Slide Masters and bloated files.

### NEVER DO
- **NEVER** draw regular shapes (`Insert > Shapes`) or static pictures on a child layout expecting collaborators to type or drop photos inside them—use **`Insert Placeholder`**.
- **NEVER** paste company logos manually onto every individual slide (bloats file size and breaks alignment).
- **NEVER** override fonts manually slide-by-slide instead of editing **Theme Fonts**.
- **NEVER** leave unused clutter layouts in a shared corporate `.potx` template.

---

## Protocol & Verification Gate

Follow [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) for multilingual execution, 2-round intake (Fast-Track skip + Pre-Build Brief), and Anti-AI-Slop rules.

- **Intake focus:** Confirm (1) brand tone, (2) 12-slot palette HEX + locked `Hyperlink`, (3) language/bilingual/RTL/CJK fonts, (4) child layout inventory (`8` core: Cover, Divider, Title+Content, 2/3-Col, Chart+Insight, KPI, Photo Grid, Quote, Closing), (5) logo/legal/date/footer/slide #/Home button, (6) `.potx`/`.pptx`/`python-pptx`, ratio (`16:9`/`4:3`/A4), B&W print.
- **Tri-slot & RTL master:** Bind `a:latin`, `a:cs`, `a:ea` (`1.15–1.35×` line spacing for diacritics/CJK); mirror title/logo/footer/slide #/nav rail horizontally for RTL with default `rtl="1"` + `algn="r"` placeholders; default templates to `Objects`/`Words` Morph (never `byChar` on cursive).
- **Verify:** All 5 parent placeholders intact (`Title`, `Text`, `Date`, `Footer`, `Slide Number`), Theme Color slots only (zero rogue RGBs), `Hyperlink == Followed Hyperlink`, real `Insert Placeholder` boxes, zero duplicate Masters, `Home > Reset` snaps cleanly, WCAG AA `>= 4.5:1` + `View > Grayscale`. Handoff via [`powerpoint-studio-orchestrator`](../../powerpoint-studio-orchestrator/SKILL.md).
