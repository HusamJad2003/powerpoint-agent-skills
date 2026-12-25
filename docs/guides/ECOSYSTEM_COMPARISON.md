# PowerPoint AI Agent Skills — Objective Ecosystem Comparison

An honest, grounded comparison between **`powerpoint-agent-skills` v8.2** (this **29-skill** library + **830-idea bank** + **16-scene composer** + **Brand DNA Engine** + executable OOXML/PptxGenJS/XSD/RTL-Morph QA toolkit) and notable public PowerPoint skill repositories on GitHub.

> **Verification Policy:** Descriptions below reflect **only** verified public repo scopes documented in our ecosystem notes — zero fabricated star counts, benchmark scores, or speculative feature claims.

---

## 1. Side-by-Side Comparison Matrix

| Repository / Skill | Skill Count | Primary Strength & Verified Scope | Ideal Use Case |
| :--- | :---: | :--- | :--- |
| **`powerpoint-agent-skills` v8.2 (This Repo)** | **29** (`1` Orchestrator + `28` Specialists) | **Full-spectrum pure PowerPoint library across 5 domains + `scripts/pptx_toolkit/`:** **830 unique pure-PowerPoint ideas** (`753` verified video IDs), **`idea_bank.py`**, **`scene_composer.py` (16 executable Brand-DNA EN/RTL scenes, 31 demo slides)**, **`brand_dna.py`**, **20 compound transitions**, Slide Master, SCQA, Merge Shapes, Glass/Neumorphism, 3D/Morph/Parallax/Kinetic Type, Video-in-Text & MP4 export, Zoom/Quizzes/Wheels, AI pipelines, linked Excel charts + batch `python-pptx`, VBA (#27), **PptxGenJS + `apply_theme.js` + XSD & RTL/Morph validator (#28)**, **Compound Scenes Bank (#29)**, Delivery, Pitch Decks & Mobile/Web. | Complete PowerPoint studio design, code generation **and** automated production QA across Windows, Linux, and macOS |
| **`anthropics/skills` (`skills/pptx`)** | **1** | Official single `.pptx` creation, reading, and XML-edit skill leveraging `PptxGenJS`, `apply_theme.js`, OOXML XSD validation, and LibreOffice QA scripts. | Lean, official single-skill baseline for programmatic `.pptx` I/O and XSD checks (Apache-2.0 components adapted with credit in `NOTICE`) |
| **`iOfficeAI/OfficeCLI` (`morph-ppt`, `morph-ppt-3d`)** | **2** | Two specialized skills focused tightly on `!!` Morph ghosting mechanics and `.glb` 3D camera paths. | Laser-focused Morph + `.glb` automation inside an OfficeCLI workflow |
| **`hugohe3/ppt-master`** | **1** | Single AI workflow skill for generating and reconstructing editable `.pptx` decks. | Streamlined single-prompt editable deck generation |
| **`jiandong01/pptx-skills`** | **3** | Three modular Markdown-to-PPTX skills (`extract-template`, `extract-charts`, `build-slides`). | Template-extract → Markdown → build pipelines |
| **`Brusdeylins/ppt-skill`** | **1** | Deterministic CLI (`pptc`) schema-validated `.pptx` editing. | Strict CLI-driven schema-safe deck patching |
| **`scientific-agent-skills` (`skills/pptx-posters`)** | **1** | Niche macro-free scientific conference poster `.pptx` generator. | Academic research posters requiring print-ready multi-column grids |
| **`geekfujiwara/powerpoint-agent-skills`** | Focused set | Theme management and AI agent presentation modes. | Lightweight theme-centric agent slide workflows |

---

## 2. How `powerpoint-agent-skills` v8.0 Extends Anthropic's `pptx` Baseline

| Capability | Anthropic `pptx` Skill | `powerpoint-agent-skills` v8.0 |
| :--- | :--- | :--- |
| **Design, Motion, 3D, Charts & Delivery Skills** | Single general `SKILL.md` | **28 modular ultra-lean skills** across 5 domains (progressive disclosure) |
| **Cross-Platform Packing (`pack.py` / `unpack.py`)** | Inline Python extract + bash `zip -XrDy` | Dedicated Windows + Linux/macOS `unpack.py` (`safe_extract`) & atomic `pack.py` (strips folder entries, `ZIP_STORED` `[Content_Types].xml`) |
| **Python 3.14 Compatibility** | Hard requires `defusedxml` | `xml_compat.py` uses `defusedxml` when installed and safely falls back to stdlib XML blocking `<!DOCTYPE`/`<!ENTITY` |
| **Placeholder Gate** | Manual `slide_text.py \| grep -iE ...` | Built-in `slide_text.py --check-placeholders` (cross-platform, non-zero exit) |
| **Arabic / RTL & Morph Safety Validator** | Not checked | **`pptx_rtl_morph.py`** wired into `validate.py`: flags cursive RTL `byChar` Morph errors, Arabic Presentation Forms hacks, missing `<mc:Fallback><p:fade/>`, and missing `rtl="1"`/`<a:cs>` (plus `--strict`) |
| **Windows Rendering Fallback** | Requires LibreOffice + `pdftoppm` | Auto-discovers `soffice` on PATH or `Program Files`, plus Windows **PowerPoint COM fallback** (`try/finally` cleanup) |
| **Visual Proof & Templates** | None bundled | 22-slide animated `.pptx` showcase, 8 live GIFs, MP4 reel, Google Slides `SlidesFromSheets.gs` bridge, and 72-page illustrated EN Guide PDF |

---

## 3. Complementary Pairing Tip
You do **not** have to choose exclusively: `powerpoint-agent-skills` follows the open **`SKILL.md`** standard, so you can pair its design/motion/storytelling skills and `scripts/pptx_toolkit/` directly alongside tools like `pptc`, `python-pptx`, `PptxGenJS`, or `marimo`.
