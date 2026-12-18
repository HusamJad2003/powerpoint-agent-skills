# GitHub AI Agent Skills Ecosystem — PowerPoint, PPTX, Office & Power BI

> **Document Type:** Verified Research Reference  
> **Verified:** December 2026 (live GitHub API metadata & HTTP 200 URL checks)  
> **Purpose:** Catalog the top open-source AI Agent Skill (`SKILL.md`) repositories for building, auditing, and automating PowerPoint decks, Office files, and Power BI / DAX / TMDL semantic models — along with canonical architecture patterns and OOXML tips for Morph and 3D models.

---

## 1. Top Verified Repositories

| # | Repository | Stars | Lang | Focus | Verified URL |
|---|---|---:|---|---|---|
| 1 | `anthropics/skills` (`skills/pptx`) | 209,372 | Python | Flagship agent-skills reference containing the complete `pptx` skill for reading, creating, editing, and XML validation | https://github.com/anthropics/skills/tree/main/skills/pptx |
| 2 | `hugohe3/ppt-master` | 85,499 | Python | Converts documents and outlines into native PowerPoint decks with shapes, transitions, animations, charts, narration, and template support | https://github.com/hugohe3/ppt-master |
| 3 | `K-Dense-AI/scientific-agent-skills` | 60,925 | Python | Large library of scientific skills (177 skills), including `pptx-posters` for academic slides and conference posters | https://github.com/K-Dense-AI/scientific-agent-skills |
| 4 | `github/awesome-copilot` | 42,252 | JavaScript | Official GitHub Copilot guidance and skills repository, including `powerbi-modeling`, `power-bi-dax-optimization`, and `power-bi-report-design-consultation` | https://github.com/github/awesome-copilot |
| 5 | `gitbrent/PptxGenJS` | 6,485 | TypeScript | Leading programmatic `.pptx` generation library for JavaScript, Node.js, React, and the browser | https://github.com/gitbrent/PptxGenJS |
| 6 | `scanny/python-pptx` | 3,618 | Python | Standard Python library for creating and modifying Open XML PowerPoint (`.pptx`) documents | https://github.com/scanny/python-pptx |
| 7 | `data-goblin/power-bi-agentic-development` | 1,136 | C# | Plugin and skill marketplace for Power BI and Microsoft Fabric: semantic models, DAX, TMDL, reports, Tabular Editor, and `pbip` | https://github.com/data-goblin/power-bi-agentic-development |
| 8 | `siril9/presentation-skill` | — | — | Generates consulting, scientific, and investor presentations with diverse layouts and deterministic quality checks | https://github.com/siril9/presentation-skill |
| 9 | `Gabberflast/academic-pptx-skill` | — | — | Tailored for academic talks, conferences, and thesis defenses with enforced Action Titles and citation hygiene | https://github.com/Gabberflast/academic-pptx-skill |
| 10 | `proyecto26/slides-ai-plugin` | — | — | Turns ideas into animated HTML decks or editable PowerPoint (`.pptx`) files | https://github.com/proyecto26/slides-ai-plugin |
| 11 | `zarazhangrui/frontend-slides` | — | — | Builds motion-rich HTML presentations or converts PowerPoint files into interactive web decks | https://github.com/zarazhangrui/frontend-slides |
| 12 | `claude-office-skills/skills` | — | — | Office skills collection including `dev-slides` for developer presentations powered by Slidev | https://github.com/claude-office-skills/skills |
| 13 | `iOfficeAI/OfficeCLI` | — | — | AI-friendly CLI for creating, inspecting, and editing `.docx`, `.xlsx`, and `.pptx` files | https://github.com/iOfficeAI/OfficeCLI |
| 14 | `zl190/md-slides` | — | — | Converts Markdown files into styled PDF, PPTX, and HTML presentations | https://github.com/zl190/md-slides |
| 15 | `npogeant/claude-pptx-skills` | 1 | Python | Prototype separating brand identity into `design/brand.tokens.json` outside `python-pptx` code | https://github.com/npogeant/claude-pptx-skills |
| 16 | `Keemboll/keemboll-bi` | 1 | Python | Skill and subagent suite for Power BI and Microsoft Fabric (modeling, DAX, TMDL, governance, and ALM) | https://github.com/Keemboll/keemboll-bi |

### Direct Power BI `SKILL.md` Links in `github/awesome-copilot`
- **Power BI Semantic Modeling:** https://github.com/github/awesome-copilot/blob/main/skills/powerbi-modeling/SKILL.md
- **Power BI DAX Optimization:** https://github.com/github/awesome-copilot/blob/main/skills/power-bi-dax-optimization/SKILL.md
- **Power BI Report Design Consultation:** https://github.com/github/awesome-copilot/blob/main/skills/power-bi-report-design-consultation/SKILL.md
- **Data-Goblin Semantic Models Plugin:** https://github.com/data-goblin/power-bi-agentic-development/tree/main/plugins/semantic-models

> **Note:** Every URL listed above returned `HTTP 200` during verification, and star counts were pulled directly from the GitHub REST API.

---

## 2. Canonical `SKILL.md` Architecture Patterns

Synthesizing `anthropics/skills/skills/pptx/SKILL.md`, `data-goblin/power-bi-agentic-development`, and `hugohe3/ppt-master`, production-grade agent skills share four architectural pillars:

### A) Progressive Disclosure Folder Layout
```text
<skill-name>/
├── SKILL.md              # Entry point: YAML frontmatter + task routing + critical rules (< 250 lines)
├── references/           # Deep guides, ribbon button encyclopedias, design recipes, DAX/OOXML specs
├── scripts/              # Helper automation (PPTX generation, XML validation, thumbnail rendering)
└── templates/            # Starter .pptx / .potx files or JSON design token definitions
```

### B) YAML Frontmatter Design
- **`name`:** Matches the exact folder name in `kebab-case`.
- **`description`:** Written in third person with explicit trigger phrases covering file extensions (`.pptx`, `.potx`, `.pbix`, `.pbip`, `.tmdl`) and action verbs (`create`, `read`, `edit`, `audit`, `optimize`).
- **`license`:** Explicit license identifier (e.g., `MIT` or `Apache-2.0`) for safe reuse.

### C) Task-to-Approach Routing
Following the pattern in `anthropics/skills/skills/pptx/SKILL.md`:

| Task | Recommended Approach |
|---|---|
| **Create** | Author a `PptxGenJS` or `python-pptx` script with explicit theme tokens and canvas size (`13.333" × 7.5"` widescreen) |
| **Edit template** | Unpack ZIP -> patch `ppt/slides/slideN.xml` -> repack -> validate schema (`validate.py`) |
| **Read / Audit** | Extract text, notes, and tables (`slide_text.py`) + render thumbnail contact sheets (`thumbnail.py`) for visual QA |

### D) Design Token Decoupling
Both `npogeant/claude-pptx-skills` and `anthropics/skills` (`apply_theme.js`) isolate brand colors and fonts inside a JSON token file or `THEME` object injected into `ppt/theme/theme1.xml` instead of scattering hard-coded hex values throughout slide code.

### E) Modular Multi-Agent Power BI Packaging
`data-goblin/power-bi-agentic-development` splits `plugins/` into focused capability domains:
`semantic-models`, `reports`, `dashboards`, `etl`, `pbip`, `pbi-desktop`, `tabular-editor`, `paginated-reports`, `custom-visuals`, `fabric-cli`, `fabric-admin`, `fabric-data-app`.  
This keeps context-window usage tight by loading only the domain required for the active task.

---

## 3. Real-World Gotchas (PptxGenJS & python-pptx)

Lessons distilled from `anthropics/skills/skills/pptx`:

1. **Default Canvas Size:** In `PptxGenJS`, `LAYOUT_16x9` equals **`10" × 5.625"`** — not `13.333" × 7.5"`. Use `LAYOUT_WIDE` (`13.333" × 7.5"`) to match modern PowerPoint 365 widescreen slides.
2. **Hex Colors:** Never include `#` or an 8-digit alpha channel in `PptxGenJS` (e.g., `"#FF0000"` or `"00000020"` corrupts XML). Use `transparency: 0-100` for fills/images and `opacity: 0.0-1.0` for shadows.
3. **Mutated Option Objects:** `PptxGenJS` converts option values into EMU in place on first use. Always construct a fresh shadow/style object for each shape.
4. **Shadow Offset Bounds:** `offset` must be `>= 0`. To cast a shadow upward, set `angle: 270` with a positive `offset`.
5. **Letter Spacing Property:** `letterSpacing` is silently ignored in `PptxGenJS`; use `charSpacing`.
6. **Bullets:** Set `bullet: true` rather than prepending a literal `•` character (which renders duplicate bullets).
7. **Three Classic `python-pptx` Limitations:**
   - There is no native `duplicate_slide()` API — only `add_slide(layout)`. Duplicate slides by cloning XML or using a helper script such as `add_slide.py`.
   - Assigning `text_frame.text = "..."` wipes formatting and collapses content into a single unstyled run. Assign `run.text` instead to preserve font, color, size, and language attributes.
   - `add_picture()` rejects `SVG` and `EMF` (`UnidentifiedImageError`). Rasterize to high-DPI `PNG` or embed via raw OOXML.
8. **Structural Validation:** Always validate relationships, `[Content_Types].xml`, and `<p:sldIdLst>` after any manual XML edit, and prune orphaned media (`clean.py`).
9. **Complex-Script / RTL Shaping in `python-pptx`:** Never reverse strings manually in Python. Set `<a:pPr rtl="1" algn="r"/>` with proper `lang` and complex-script font definitions (`<a:cs>`) so PowerPoint handles bidirectional text shaping natively.

---

## 4. OOXML Tips for Morph Transitions & 3D Models

### A) Official Morph Transition XML (`p159:morph`)
Morph is defined in the `[MS-PPTX]` extension namespace:
`http://schemas.microsoft.com/office/powerpoint/2015/09/main`  
Wrap it inside `<mc:AlternateContent>` so older viewers fall back gracefully to `<p:fade/>`:

```xml
<mc:AlternateContent xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006">
  <mc:Choice xmlns:p159="http://schemas.microsoft.com/office/powerpoint/2015/09/main" Requires="p159">
    <p:transition spd="med" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"
                  xmlns:p14="http://schemas.microsoft.com/office/powerpoint/2010/main" p14:dur="900">
      <p159:morph option="byObject"/>
    </p:transition>
  </mc:Choice>
  <mc:Fallback>
    <p:transition xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
      <p:fade/>
    </p:transition>
  </mc:Fallback>
</mc:AlternateContent>
```

### B) Valid `ST_TransitionMorphOption` Values
| XML Value | UI Label | Use Case |
|---|---|---|
| `byObject` | Objects | Shapes, photos, cards, and 3D models (default) |
| `byWord` | Words | Repositioning shared words or sliding headlines between slides |
| `byChar` | Characters | Anagrams and kinetic character-by-character reveals |

### C) Programmatic `!!` Matching Rule in OOXML
When injecting Morph via `python-pptx`, ensure the shape's `name` attribute (`<p:cNvPr id="..." name="!!heroCard"/>`) matches **identically** across consecutive slides with the **`!!`** prefix, and keep each `!!name` unique inside its slide (`1:1` mapping).

### D) 3D Model Tips (`.glb` / `.glTF`)
- Prefer **`.glb`** (single binary glTF 2.0 bundling geometry, textures, and animation clips) inserted via PowerPoint or cloned from a starter template.
- Never fabricate manual `rId` relationships for 3D models without updating `[Content_Types].xml` (mapping `glb` to `model/gltf-binary` or cloning from a PowerPoint-authored slide), because PowerPoint automatically generates a fallback preview PNG for viewers without WebGL/Direct3D.
- Keep polygon counts modest and textures compressed for smooth 60fps playback (see `microsoft-powerpoint-3d-morph-motion.md`).

---

## 5. Official References

- Anthropic Agent Skills Repository: https://github.com/anthropics/skills
- Anthropic PPTX Skill (`SKILL.md`): https://github.com/anthropics/skills/tree/main/skills/pptx
- python-pptx Official Repo: https://github.com/scanny/python-pptx
- PptxGenJS Official Repo: https://github.com/gitbrent/PptxGenJS
- GitHub Awesome Copilot: https://github.com/github/awesome-copilot
- Data-Goblin Power BI Agentic Development: https://github.com/data-goblin/power-bi-agentic-development
- Hugo He `ppt-master`: https://github.com/hugohe3/ppt-master
- K-Dense Scientific Agent Skills: https://github.com/K-Dense-AI/scientific-agent-skills
- Microsoft Support — Morph Transition Tips and Tricks: https://support.microsoft.com/en-us/office/morph-transition-tips-and-tricks-bc7f48ff-f152-4ee8-9081-d3121788024f
