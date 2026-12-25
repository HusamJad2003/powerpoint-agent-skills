# AI Presentation Deck Workflows

> Every workflow preserves **factual grounding**, **native `.pptx` editability**, and **Arabic RTL accuracy**. Click paths use the official Microsoft PowerPoint **English UI**.

---

## 1. The 3-Step AI Presentation Pipeline

```text
[1. Deep Research & Sources]     [2. Storyline + Blueprint]       [3. Bespoke Blank-Canvas Build]
 Gemini / ChatGPT Deep Research   Claude / ChatGPT (SCQA) +        Blank 16:9 Canvas + Brand DNA +
 or verified PDFs & CSV data ->   idea_bank.py --synthesize   ->   ooxml_primitives.py + QA Gates
 (Zero fabricated stats)          -> blueprint.json + gate         (anti_template_gate + validate)
```

- **Expected Result:** Executive-grade strategic depth combined with fast, cohesive visual polish—avoiding generic AI filler slides.

---

## 2. Gamma.app (Fastest Styled Deck + Brand Theme Import)

1. Go to **`Create > Generate`** (or **`Paste in text`** for a pre-approved Claude/ChatGPT outline, or **`Import file / URL`** for manuals and PDFs).
2. Choose **`Presentation`**, set card count (free tier max: **`10` cards**), pick language (EN or AR), and set **Text Density: `Brief`** *(never pick Detailed on first pass)*.
3. **Extract Brand DNA Tokens Only:** Go to **`Home > Import > Import a theme`** to pull exact brand palette/font tokens only — never clone repeated card-grid layouts into final executive decks.
4. Review and drag-reorder outline cards (click `Try again` if weak). Choose **AI Images**, Stock, Web, or Placeholders + color mood, then click **`Generate`**.
5. Refine using **`Edit with AI`** (swap themes, insert Smart Diagrams, expand selected cards).
6. **Remove Free-Tier Watermark:** Click **`Slide menu > Edit Theme`** and toggle off the badge/watermark.
7. Present directly (`Ctrl + Enter`, `Esc` to exit) or export to `.pptx` / `.pdf`.
- **Expected Visual Result:** A fast exploratory draft in under 60 seconds. *(Zero-Template Caveat: never ship raw Gamma card-grid templates or rasterized charts as a final deck — rebuild bespoke slides from a blank 16:9 canvas via `blueprint.json` + `ooxml_primitives.py` so every slide passes `anti_template_gate.py`.)*

---

## 3. Microsoft Copilot, Design Ideas & Custom Markdown Skills

1. **Dock Copilot & Designer:**
   - Open **`Home > Copilot`** (top-right) → right-click → **`Dock`** (or `Move to Top`).
   - Pair with **`Design > Designer (Design Ideas)`** for instant layout variations on any content slide.
2. **Document/Data-to-Deck (`@PowerPoint` Agent):**
   - Open `microsoft365.com` Copilot → type **`@PowerPoint`** + **`/`** to attach a **cloud-saved** Word or tabular data file *(un-synced local files fail!)*.
   - Answer clarifying prompts (audience, tone, slide count) and choose a theme (e.g., `Horizon`).
3. **Interactive Filterable Slides:**
   - Type **`@`** → pick **`Create interactive slide`** → attach a financial data table (`+`) → select **`Clean and minimal`** → click **`Confirm`** to generate filterable charts with hover tooltips.
4. **Custom `.md` Skills Inside Copilot:**
   - Open **`Manage Skills > Custom Skills > Add Skill > Create Manually`**.
   - Provide a **Name** (e.g., `Office icon replacer`), **Description**, and plain-English instructions (stored as `.md` in OneDrive). Toggle **On** and call anytime via **`@SkillName`**.
5. **Post-Generation Cleanup:** Copilot animates elements one-by-one—always regroup cards and audit `Animation Pane` before presenting.
- **Expected Visual Result:** Native `.pptx` slides inheriting real Slide Master placeholders, editable tables, and theme tokens with zero third-party upload risk inside Microsoft 365.

---

## 4. ChatGPT + ClassPoint + AIPRM + Canva Connector

1. **ChatGPT + AIPRM Outlines:** Use **AIPRM** Chrome prompt templates to draft structured lesson or pitch outlines tailored to grade level, role, or executive brief.
2. **Official ChatGPT PowerPoint Add-in (In-App):** Open the ChatGPT sidebar inside desktop PowerPoint to **Build, Update, Understand, or Polish** slides using native editable shapes and text boxes.
3. **ChatGPT + Canva Connector:**
   - Go to **`Settings > Apps & Connectors > Canva > Connect`**.
   - Draft and approve the outline first, then prompt: *"Use the Canva app to create a full presentation based on the outline above. Keep layout minimal for executives."* → click **`View in Canva`**.
4. **Style-DNA Cloning Prompt Workflow:**
   - Upload a reference slide screenshot to ChatGPT and request exact palette hex codes, grid geometry, typography pairing, and layout rules packaged into **2 reusable prompts**: *(1) Style Master Prompt* + *(2) Deck Generation Prompt*.
   - Reuse those prompts inside any source-grounded PDF assistant alongside verified documents.
5. **ClassPoint Live Classroom Layer:** Install desktop **ClassPoint** (`classpoint.io`) to read finished slide text and auto-generate `Word Cloud` warm-ups and 8 interactive quiz question types directly inside Slide Show mode.
- **Expected Visual Result:** Rapid outline-to-slide creation inside PowerPoint with live audience participation baked in.

---

## 5. Claude: Storylining, Connectors, Style Guides & HTML Slides

1. **Optional Live App Connectors:** In Claude, open **`Sidebar > Settings > Connectors`** to connect **Gmail**, **Google Calendar**, **GitHub**, or **Notion** for real project context.
2. **3-Part Storylining Prompt Structure:**
   - **Outline:** Target audience, presenter role, and objective.
   - **Context:** Verified source data and storyline structure (SCQA / Pyramid).
   - **Guardrails:** Explicit slide constraints — *"Start with a visual overview; 1 concept per slide; short Action Title + 2–4 concise bullets max per slide."*
3. **Direct Gamma Handoff:** Once satisfied with the outline, prompt **`"Create with Gamma"`**.
4. **Bespoke Blank-Canvas Synthesis (`v9.0`) & Consulting `.md` Guides:**
   - Start every new deck on a **blank 16:9 canvas** with Brand DNA tokens only — run `idea_bank.py --synthesize` to compose bespoke A1–A6 primitives into a validated `blueprint.json` (`blueprint_gate.py`), then build native `.pptx` slides via `ooxml_primitives.py` and verify with `anti_template_gate.py` + `office/validate.py --strict`.
   - Attach a `.md` consulting style-guide file specifying whitespace, alignment, and action-title rules to enforce McKinsey/BCG discipline without cloning templates.
5. **Standalone Interactive HTML Slides & Dashboards:**
   - Prompt Claude for a single `.html` deck/dashboard incorporating brand design tokens, animated radar/ticker charts, a **`Light/Dark Mode` toggle**, and a **`CSV file upload`** button *(remind users: replacement CSVs must preserve identical column names!)*.
- **Expected Visual Result:** Rigorous executive narrative structure shipping either bespoke blank-canvas `.pptx` decks (zero template cloning) or zero-PowerPoint interactive web decks.

---

## 6. Canva Magic Design & PopAI

### Canva Magic Design
1. Open **`Canva Docs > Magic Write`** to generate a concise slide-by-slide outline.
2. Open a blank **`Presentation`**, click the **`Magic Button`** (bottom-right) → **`Magic Design`**.
3. Paste your structured prompt/outline, choose a visual style, and click **`Create my presentation`**.
4. Swap generic stock photos for verified brand assets, then export via **`Share > Download`**.

### PopAI (Rapid Document & PDF → Slide Cards)
1. Upload a source PDF, study guide, or structured notes file inside **PopAI**'s presentation builder.
2. Review and trim the generated slide outline card-by-card (specify audience, language, and slide count).
3. Pick a clean layout theme, generate the deck, adjust dense slides, and export as `.pptx` or `.pdf` for final desktop PowerPoint polish.
- **Expected Visual Result:** Fast first-draft visual storytelling decks derived directly from uploaded reading material.

---

## 7. Napkin AI & Nano Banana 2 (Diagrams & 2K Animatable Infographics)

### Napkin AI (Text → Editable Native `.pptx` Vector Diagrams)
1. Paste plain text (English or **Arabic**) or **`Import from File`** (supports existing `.pptx` files).
2. Highlight any structured block (SWOT, 4-stage cycle, hierarchy, process) and click the **`Spark`** icon.
3. Choose a generated visual metaphor, customize colors, icons, and fonts.
4. **CRITICAL — Export strictly as `.pptx` (NOT `.png`):** Every arrow, circle, icon, and text box lands as an **independent native PowerPoint object** so you can animate each step sequentially (`Fly In` / `Float In`).
- **Expected Visual Result:** Agency-quality vector diagrams in seconds that remain 100% editable and animatable inside PowerPoint.

### Nano Banana 2 (Rough Sketch → `2K` Isometric Infographic → Animatable Layer)
1. Draw a rough wireframe sketch in PowerPoint (e.g., funnel triangles or 4 SWOT boxes) and copy/save as PNG.
2. Open **Leonardo AI (Nano Banana 2)** (or Gemini integration): set **`16:9`**, **`2K resolution`**, Image Guidance **ON**, disable heavy style overrides, and prompt for a clean 3D/isometric or modern flat infographic.
3. **2-Pass Trick for Animation:** Run a second edit pass on the generated visual:
   > *"Remove the four central SWOT circles and their inside content and ensure everything else remains unchanged."*
4. Place the clean **empty background** PNG on your slide, then overlay crisp native PowerPoint shapes, text boxes, icons, and `Morph`/Entrance animations on top.
- **Expected Visual Result:** Studio-quality `2K` isometric illustrations whose foreground KPI cards pop in smoothly rather than sitting locked inside a flat raster image.

---

## 8. Word-to-PowerPoint 1-Click Export

> **Important:** This built-in AI conversion works only in **Word for the Web (`office.com`)**, NOT Desktop Word.

1. Copy structured content with clear Heading 1 / Heading 2 hierarchy (`Ctrl + A`, `Ctrl + C`).
2. Open **`office.com` → Word for the Web** and paste into a blank document.
3. Click **`File > Export > Export to PowerPoint presentation`**.
4. Choose a visual design theme, wait for generation, then open PowerPoint for the Web → **`File > Download a Copy`** to polish offline.
- **Expected Visual Result:** An instant themed `.pptx` draft mapped directly from your document headings in under 30 seconds.

---

## 9. Arabic AI Deck Workflows & Specialty Data Tools

| Workflow / Tool | Exact Steps | Key Tip / Gotcha |
| :--- | :--- | :--- |
| **Kimi Slides (Free Native Arabic RTL)** | Enter Arabic/EN prompt → pick **`Adaptive Mode`** → **`Download > PPT`** → toggle **ON** **`Slide Transitions`** + **`Embedded Fonts`** | Never pick `Preset Mode` when rich layouts are needed; always embed fonts so Arabic renders cleanly across PCs. |
| **Julius AI (1.2 Max)** | Upload academic papers or CSV data tables → specify slide count & visual tone → export **`.pptx`** | Strong choice for **fully editable native charts** and zero watermarks. |
| **AnyGen** | Prompt research topic → auto-searches live web stats + generates visuals → exports **`.pptx` + source citation sheet** | Always spot-check cited source URLs in the bundled citation sheet before publishing. |
| **Google Gemini Canvas** | Draft outline → enable **Canvas** → preview interactive browser slides | Exports **HTML only** (use for live web demos, not native `.pptx` delivery). |

---

## 10. 2026 Extended AI Tool Directory & Head-to-Head Benchmarks

> Synthesized from cross-tool tests across consulting, academic, and multilingual Arabic/English decks.

| Tool / Platform | Exact Setup / Key Feature | `.pptx` Editability | Critical Tip / Gotcha |
| :--- | :--- | :---: | :--- |
| **GLM 4.7 (`chat.z.ai`)** | Upload source PDFs/Excel + specify slide count, audience, hex palette & structure | **Editable `.pptx`** | Strong free/fast alternative for structured editable decks |
| **Perceptis / Perceptus** | `Slidekick` (single slide), **`Slide Library` (73 layouts)**, `Knowledge Base`, **`Complete Deck`** (up to `30` slides) | **Editable `.pptx`!** | **Turn `Auto-Approved Storyline` OFF** to audit Action Titles first! Specify what to keep unchanged during edits |
| **Decki** | Consulting/finance-grade density modeled on McKinsey/BCG/Bain layouts | **Editable `.pptx`** | Outperforms Gamma for board/finance chart density |
| **Skywork AI** | `Fast` / `Deep` / `Lighten` modes + **`Nano Banana Pro`** model (`1,000–1,400` trial credits) | **Editable `.pptx`** (separate text + image layers) | Attach reference files/URLs for source grounding |
| **AIPPT (`Generate Dynamic Slide`)** | Arabic / Egyptian dialect / English, `Imagen 4` or `Flux Context Ultra Free`, ref PDF upload | Editable cards / `.pptx` | Always upload a reference PDF for curriculum/report accuracy |
| **Kimi.ai (`K2` Model)** | Switch dropdown **`K1.5 → K2`** → attach PDF/Word/Excel/PPTX → click **`Slides`** | **Editable `.pptx`** + embedded fonts | Always toggle **`Embedded Fonts`** + **`Adaptive Mode`** for Arabic |
| **Gamma 3.0 / 5 Updates** | **`Agent Mode`**, **Gamma API**, `Classic` (editable blocks) vs `Studio` (single graphic/card), **`Traditional 16:9`** vs `Fluid`, `---` card separator, **Per-Slide Analytics**, `Reset Styling` | `.pptx` / `.pdf` / LinkedIn selected cards | In Present mode: **`S`** = Spotlight, **`E`** = Live Edit. **Delete `---` junk intros** when pasting scripts! |
| **Microsoft 365 Copilot (2026)** | Model switcher (`Claude Opus 5`, `GPT-5.6`, `Auto`), **Brand Kits** (`+ > Select a Brand`), **Recorded Skills**, **`@create interactive slide`**, **Copilot Notebooks** | **Native `.pptx`** + editable Excel charts | Specify **audience + presentation duration** in prompt! **Known bug:** Desktop PPT *"Create from file"* frequently fails on PDFs — outline externally first. `Picture Format > Edit Picture > Erase` removes photo clutter |
| **Claude (`Sonnet 4.6` / Desktop / MCP)** | Free **`Sonnet 4.6`** + PDF upload (**compress `>31 MB` via `PI7 PDF Tool`**!); **Photo-of-Paper-Sketch → Native PPTX Shapes**; **Higgsfield MCP** (`Allowed Websites` whitelist + `GPT 2.6 2K` + `Slide Zoom Prompt Builder`) | **Native `.pptx`** (or `index.html`) | Account-level system prompts can be ignored inside PPT plugin — attach a **Markdown `.md` Skill file** enforcing Action Titles & rules! |
| **Gemini Thinking + Canvas → Slides** | Draft outline in **`Thinking`** mode first → enable **`Tools > Canvas`** → **`Export to Slides`** | Google Slides / HTML | If images show watermarks in Google Slides, use **`Insert > Image > Generate image`** to replace! |
| **ChatGPT Add-in + Canvas** | `Insert > Add-ins > ChatGPT for PowerPoint` (`Topic / Text / YouTube / File`, **`Build / Update / Understand / Polish`**); Web **`Canvas` + Web Search** → *"Export as PowerPoint"* | **Native `.pptx`** shapes | Older desktop Office blocking add-in? Run **free in PowerPoint Online**! |
| **PopAI** | **`7–255` slides**, density (`Bullet/Normal/Detailed`), roles (`Teacher/Student/Business`), `Standard` / `GPT-4`, Chrome ext | Web / `.pptx` / `.pdf` | Pair with uploaded reference deck for accuracy |
| **NotebookLM (2026 Notes)** | `Discover sources` + **Style-DNA 2-Prompt Pipeline** (`Conversational Goal`); ask explicitly for code-generated editable PPTX | Static image PPTX (default) w/ watermark | When patching Arabic text over static exports, **`GE SS Text Light`** often matches NotebookLM's rendered font |
| **Sendsteps / Plus AI / Tome** | Sendsteps (live classroom Q&A), Plus AI (existing Slides/PPT), Tome (web-hosted story) | Mixed | Pick per audience interactivity vs `.pptx` mandate |

### 2026 Benchmark: 3 Academic Papers → 12-Slide Deck (*Gurru Tech Solutions*)
- **Google Gemini Canvas:** Basic visuals, **HTML only** (no `.pptx`/`.pdf`).
- **NotebookLM:** High visual quality, exports `.pptx`/`.pdf`, **static image slides + watermark** (small edits regenerate the whole slide).
- **Julius AI (`1.2 Max`) — Editability Winner:** Built-in templates, Drive/OneDrive link, **100% editable native `.pptx` text + data charts, zero watermarks**.

### Anti-Hallucination & Data-Budget Rules
- Never paste **thousands of raw CSV/JSON rows** into an LLM slide/chart prompt (for `Plotly.js` HTML decks, pass **1 sample JSON row** schema only!).
- Never trust AI-calculated chart callout numbers or citations without cross-checking source documents (audit AnyGen's exported citation sheet!).
- Always specify **audience, presentation duration, language, and tone** inside Copilot/Gamma/Kimi/Perceptis prompts.

---

<!-- ARCHIVED_FULL_SKILL_DETAILS_V7 -->
## Quick Reference Appendix (Archived Verbatim from `SKILL.md`)

# PowerPoint AI Presentation Pipelines

Combine **grounded research & consulting storylining** with the right **AI visualization engine** so decks look agency-grade while staying accurate, editable, and **Arabic RTL-ready**.

---

## Golden Rule: Research ≠ Visualization
Never expect strategic depth from a 1-line prompt inside a slide generator:
1. **Deep Research & Facts:** Run **Deep Research** (Gemini / ChatGPT) or upload verified PDFs/CSV datasets.
2. **Structured Storyline:** Prompt **Claude / ChatGPT** using *Outline + Context + Guardrails* (SCQA / Pyramid, 1 Action Title + 2–4 concise bullets per slide).
3. **Visual Rendering:** Send the approved outline to **Gamma**, **Microsoft Copilot**, **Napkin AI** (`.pptx`), **Kimi Slides** (Arabic RTL), **Canva Magic Design**, **PopAI**, or **Nano Banana 2**.

---

## Progressive Disclosure Reference
- [AI Presentation Workflows & Tool Comparison Matrix](./ai-deck-workflows.md) — Step-by-step workflows for Gamma, Claude, ChatGPT, Copilot, Canva Magic Design, Kimi Slides, PopAI, Napkin AI, Nano Banana 2, Julius AI, AnyGen, Word-to-PPT, and Arabic RTL recovery fixes.
- [Editable Vector Diagram Geometry Reference](../../../docs/guides/GAMMA_STYLE_DIAGRAMS.md) — Reference for custom editable vector diagrams and RTL-mirrored geometry (**Zero-Template Rule (`v9.0`):** never rebuild decks as uniform rounded card grids or repeated Bento templates).

---

## Quick AI Tool Selector
| Goal | Recommended Tool | Export Editability | Arabic RTL |
| :--- | :--- | :--- | :--- |
| Fastest styled pitch / card deck | **Gamma.app** (`Brief` density) | `.pptx` / `.pdf` (charts often static) | Excellent |
| Consulting storyline + Bespoke Build / HTML | **Claude** (`Outline + Context + Guardrails` + `blueprint.json`) | Bespoke blank-canvas `.pptx` (`ooxml_primitives.py`) or `.html` | Excellent |
| Native M365 Docs/Data → Slides | **Microsoft Copilot** (`@PowerPoint` + `/file`) | Native `.pptx` (preserves Slide Master) | Good |
| In-app build/polish + live classroom quiz | **ChatGPT Add-in + AIPRM + ClassPoint** | Native editable `.pptx` shapes/text | Strong |
| Branded visual drafts & social decks | **Canva Magic Design** (`Magic Write`) | Canva / `.pptx` (verify fonts) | Strong |
| Free Arabic RTL editable deck | **Kimi Slides** (`Adaptive Mode` + `Embedded Fonts`) | Editable `.pptx` + transitions | **Native RTL** |
| Fast PDF/doc → slide summary cards | **PopAI** (document upload → outline) | Web / `.pptx` / `.pdf` | Good |
| Plain text → editable animated diagrams | **Napkin AI** (Spark icon → export **`.pptx`**) | **Editable native vector shapes** | Supported |
| Rough sketch → 2K isometric infographic | **Nano Banana 2** (2-pass empty-BG trick) | `16:9` `2K` PNG + native PPTX overlay | Visual check |
| Word document → deck in 1 click | **Word for the Web** (`Export to PowerPoint`) | Native `.pptx` | Good |
| Data-heavy research deck w/ live charts | **Julius AI** / **AnyGen** | Editable `.pptx` (+ source table export) | Good |

---

## Core Verification Checklist
- Review and edit the AI-generated **outline** *before* clicking Generate.
- Open every exported `.pptx` in desktop PowerPoint to verify fonts, Arabic RTL shaping, chart editability, and margins.
- Remove free-tier watermarks (e.g., Gamma `Slide menu > Edit Theme`) and replace generic or watermarked stock visuals.
- Re-audit Copilot auto-animations (Copilot animates elements one-by-one; regroup logically).

---

## ALWAYS DO / NEVER DO

### ALWAYS DO
- **ALWAYS** separate **Deep Research + Storylining** from **Visual Rendering**—feed real source documents instead of vague 2-word prompts.
- **ALWAYS** keep Gamma text density set to **`Brief`** during generation and expand only specific cards afterward.
- **ALWAYS** export **Napkin AI** diagrams as **`.pptx`** (never `.png`) when you want to edit or animate individual shapes sequentially.
- **ALWAYS** select **`Adaptive Mode`** and enable **`Embedded Fonts`** when exporting Arabic `.pptx` decks from **Kimi Slides**.
- **ALWAYS** synthesize new decks from a **blank 16:9 canvas** with Brand DNA tokens via `idea_bank.py --synthesize` → `blueprint.json` (`blueprint_gate.py`) → `ooxml_primitives.py` and verify with `anti_template_gate.py` + `office/validate.py --strict` — never clone `.pptx`/`.potx` or SlidesGo templates.
- **ALWAYS** verify every AI-generated statistic, citation, chart axis, and Arabic glyph before executive delivery.

### NEVER DO
- **NEVER** try running Word's **`Export to PowerPoint`** feature in Desktop Word—it lives exclusively in **Word for the Web** (`office.com`).
- **NEVER** assume Gamma or Canva exported charts are natively editable inside PowerPoint's Chart Data Editor—use Julius AI, AnyGen, or native PowerPoint charts for finance decks.
- **NEVER** try animating a flat AI-generated infographic PNG directly without running the **2-pass empty background** removal step first.
- **NEVER** upload confidential enterprise or client records to consumer cloud AI tools without explicit data-governance approval.
- **NEVER** leave `Google Gemini Canvas` HTML outputs expected to act as native `.pptx` files—Canvas exports HTML only.

---

## Protocol & Verification Gate

Follow [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) for multilingual execution, 2-round intake (Fast-Track skip + Pre-Build Brief), and Anti-AI-Slop rules.

- **Intake focus:** Confirm (1) sources & confidentiality (bar consumer cloud tools for confidential data), (2) audience/slide count (`8–12` SCQA), (3) AI stack & editability, (4) Brand DNA tokens + bespoke `blueprint.json` (`idea_bank.py --synthesize`), (5) language/script/font embedding, (6) post-export finish (`.pptx`/PDF/quiz add-in).
- **Script routing:** RTL -> **Kimi Slides** (`Adaptive Mode` + `Embedded Fonts`) or blank-canvas `ooxml_primitives.py` (`rtl="1"`); CJK/Indic/Cyrillic -> verify embedded fonts; never let raster AI draw dense non-Latin copy (use 2-pass empty-BG + native overlay).
- **Verify:** Approve outline and `blueprint.json` (`blueprint_gate.py`) before generating; inspect `.pptx` in desktop PowerPoint and run `anti_template_gate.py` + `office/validate.py --strict` for font embedding, chart editability, RTL/BiDi shaping, stripped free-tier watermarks, regrouped Copilot animations, and source-checked numbers/units. Handoff polish via [`powerpoint-studio-orchestrator`](../../powerpoint-studio-orchestrator/SKILL.md).
