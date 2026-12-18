# AI Presentation Deck Workflows (EN + AR)

> Every workflow preserves **factual grounding**, **native `.pptx` editability**, and **Arabic RTL accuracy**. Click paths use `English UI | الواجهة العربية`.

---

## 1. The 3-Step AI Presentation Pipeline

```text
[1. Deep Research & Sources]     [2. Structured Storyline]        [3. Visualization Layer]
 Gemini / ChatGPT Deep Research   Claude / ChatGPT using           Gamma.app / Copilot / Kimi /
 or verified PDFs & Excel data -> SCQA / Pyramid + Guardrails   -> Napkin AI (.pptx) / Corporate
 (Zero fabricated stats)          (1 Action Title + 2-4 bullets)   Slide Master Template
```

- **Expected Result:** Executive-grade strategic depth combined with fast, cohesive visual polish—avoiding generic AI filler slides.

---

## 2. Gamma.app (Fastest Styled Deck + Brand Theme Import)

1. Go to **`Create > Generate`** (or **`Paste in text`** for a pre-approved Claude/ChatGPT outline, or **`Import file / URL`** for manuals and PDFs).
2. Choose **`Presentation`**, set card count (free tier max: **`10` cards**), pick language (EN or AR), and set **Text Density: `Brief`** *(never pick Detailed on first pass)*.
3. **Import Brand Theme:** Go to **`Home > Import > Import a theme`** to pull exact colors and fonts from an existing `.pptx` or Google Slides template.
4. Review and drag-reorder outline cards (click `Try again` if weak). Choose **AI Images**, Stock, Web, or Placeholders + color mood, then click **`Generate`**.
5. Refine using **`Edit with AI`** (swap themes, insert Smart Diagrams, expand selected cards).
6. **Remove Free-Tier Watermark:** Click **`Slide menu > Edit Theme`** and toggle off the badge/watermark.
7. Present directly (`Ctrl + Enter`, `Esc` to exit) or export to `.pptx` / `.pdf`.
- **Expected Visual Result:** A balanced, color-coordinated card deck in under 60 seconds. *(Caveat: verify charts after `.pptx` export—Gamma charts frequently rasterize or convert to non-native objects.)*

---

## 3. Microsoft Copilot, Design Ideas & Custom Markdown Skills

1. **Dock Copilot & Designer:**
   - Open **`Home > Copilot | الشريط الرئيسي > Copilot`** (top-right) → right-click → **`Dock`** (or `Move to Top`).
   - Pair with **`Design > Designer (Design Ideas) | تصميم > المصمم`** for instant layout variations on any content slide.
2. **Excel/Word-to-Deck (`@PowerPoint` Agent):**
   - Open `microsoft365.com` Copilot → type **`@PowerPoint`** + **`/`** to attach a **cloud-saved** Excel or Word file *(un-synced local files fail!)*.
   - Answer clarifying prompts (audience, tone, slide count) and choose a theme (e.g., `Horizon`).
3. **Interactive Filterable Slides:**
   - Type **`@`** → pick **`Create interactive slide`** → attach an Excel financial sheet (`+`) → select **`Clean and minimal`** → click **`Confirm`** to generate filterable charts with hover tooltips.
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
4. **Template-Aware Editing & Consulting `.md` Guides:**
   - Open your corporate `.pptx` template first and instruct Claude to *reuse existing Slide Master layouts*—never build from a blank slide.
   - Attach a `.md` consulting style-guide file specifying whitespace, alignment, and action-title rules to enforce McKinsey/BCG discipline.
5. **Standalone Interactive HTML Slides & Dashboards:**
   - Prompt Claude for a single `.html` deck/dashboard incorporating brand design tokens, animated radar/ticker charts, a **`Light/Dark Mode` toggle**, and a **`CSV file upload`** button *(remind users: replacement CSVs must preserve identical column names!)*.
- **Expected Visual Result:** Rigorous executive narrative structure with option to ship either native template-compliant `.pptx` decks or zero-PowerPoint interactive web decks.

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
3. Click **`File > Export > Export to PowerPoint presentation | ملف > تصدير > التصدير إلى عرض تقديمي في PowerPoint`**.
4. Choose a visual design theme, wait for generation, then open PowerPoint for the Web → **`File > Download a Copy`** to polish offline.
- **Expected Visual Result:** An instant themed `.pptx` draft mapped directly from your document headings in under 30 seconds.

---

## 9. Arabic AI Deck Workflows & Specialty Data Tools

| Workflow / Tool | Exact Steps | Key Tip / Gotcha |
| :--- | :--- | :--- |
| **Kimi Slides (Free Native Arabic RTL)** | Enter Arabic/EN prompt → pick **`Adaptive Mode`** → **`Download > PPT`** → toggle **ON** **`Slide Transitions`** + **`Embedded Fonts`** | Never pick `Preset Mode` when rich layouts are needed; always embed fonts so Arabic renders cleanly across PCs. |
| **SlidesGo Free Arabic Workaround** | Set Language: **`Auto`** → download **PDF** (free tier) → convert via **iLovePDF (`PDF to PPTX`)** → open in PowerPoint | If Arabic letters scramble after conversion, select all text boxes and change font to **`Dubai`**, **`Arial`**, or **`Tajawal`**. |
| **Julius AI (1.2 Max)** | Upload academic papers or Excel sheets → specify slide count & visual tone → export **`.pptx`** | Strong choice for **fully editable native charts** and zero watermarks. |
| **AnyGen** | Prompt research topic → auto-searches live web stats + generates visuals → exports **`.pptx` + Excel source list** | Always spot-check cited source URLs in the bundled Excel sheet before publishing. |
| **Google Gemini Canvas** | Draft outline → enable **Canvas** → preview interactive browser slides | Exports **HTML only** (use for live web demos, not native `.pptx` delivery). |
