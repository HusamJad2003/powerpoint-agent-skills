# PowerPoint AI Agent Skills — Objective Ecosystem Comparison

An honest, grounded comparison between **`powerpoint-agent-skills`** (this **23-skill** library) and notable public PowerPoint skill repositories on GitHub.

> **Verification Policy:** Descriptions below reflect **only** verified public repo scopes documented in our ecosystem notes — zero fabricated star counts, benchmark scores, or speculative feature claims.

---

## 1. Side-by-Side Comparison Matrix

| Repository / Skill | Skill Count | Primary Strength & Verified Scope | Ideal Use Case |
| :--- | :---: | :--- | :--- |
| **`powerpoint-agent-skills` (This Repo)** | **23** (`1` Orchestrator + `22` Specialists) | **Full-spectrum pure PowerPoint library across 5 domains:** Slide Master, consulting SCQA & 1,000-slide benchmarks, Merge Shapes, Glass/Neumorphism, 3D/Morph/Parallax/Kinetic Text, Video-in-Text & MP4 export, Zoom/Quizzes/Wheels, AI pipelines, linked Excel charts + batch `python-pptx`, Speaker Notes/Delivery, Pitch Decks/Company Profiles & Mobile/Web. Ships **8 real PowerPoint Morph GIFs**, **22-slide `.pptx`**, **378-technique encyclopedia**, **multilingual LTR/RTL/CJK/BiDi protocol**, **2-round discovery interview**, and **exact token budgets**. | Complete PowerPoint studio workflows across any language, team, or `SKILL.md` agent |
| **`anthropics/skills` (`skills/pptx`)** | **1** | Official single `.pptx` creation, reading, and XML-editing skill leveraging `PptxGenJS` and `markitdown`. | Lean, official single-skill baseline for programmatic `.pptx` I/O and edits |
| **`iOfficeAI/OfficeCLI` (`morph-ppt`, `morph-ppt-3d`)** | **2** | Two specialized skills focused tightly on `!!` Morph ghosting mechanics and `.glb` 3D camera paths. | Laser-focused Morph + `.glb` automation inside an OfficeCLI workflow |
| **`hugohe3/ppt-master`** | **1** | Single AI workflow skill for generating and reconstructing editable `.pptx` decks. | Streamlined single-prompt editable deck generation |
| **`jiandong01/pptx-skills`** | **3** | Three modular Markdown-to-PPTX skills (`extract-template`, `extract-charts`, `build-slides`). | Template-extract → Markdown → build pipelines |
| **`Brusdeylins/ppt-skill`** | **1** | Deterministic CLI (`pptc`) schema-validated `.pptx` editing. | Strict CLI-driven schema-safe deck patching |
| **`scientific-agent-skills` (`skills/pptx-posters`)** | **1** | Niche macro-free scientific conference poster `.pptx` generator. | Academic research posters requiring print-ready multi-column grids |
| **`geekfujiwara/powerpoint-agent-skills`** | Focused set | Theme management and AI agent presentation modes. | Lightweight theme-centric agent slide workflows |

---

## 2. How to Pick the Right Tool (Fair Credit Where Due)

- **Pick `anthropics/skills` (`skills/pptx`)** if you want the **smallest official single-file footprint** for reading/editing `.pptx` XML with `PptxGenJS` or `markitdown`.
- **Pick `Brusdeylins/ppt-skill`** if you specifically want a **deterministic schema-validated CLI (`pptc`)**.
- **Pick `scientific-agent-skills` (`pptx-posters`)** if you only ever build **macro-free academic conference posters**.
- **Pick `jiandong01/pptx-skills`** for a minimal 3-step **`extract-template` → `extract-charts` → `build-slides`** Markdown loop.
- **Pick `iOfficeAI/OfficeCLI`** when already embedded in OfficeCLI for `!!` Morph ghosting & `.glb` camera paths.
- **Pick `hugohe3/ppt-master`** or **`geekfujiwara/powerpoint-agent-skills`** if you prefer a single/compact generation workflow or theme-management mode.
- **Pick `powerpoint-agent-skills` (this 23-skill library)** when you want:
  1. **8+ years of hands-on PowerPoint craft** distilled into 23 crisp, single-responsibility skills across **5 full domains**.
  2. **Only ~3,594 est. startup tokens** (`chars/4`) via progressive disclosure — load one specialist (`~4.3–8.2K`) instead of bloating context!
  3. **Real Proof, Not Just Prompts:** 8 looping GIFs + MP4 reel + 22-slide `templates/PowerPoint_3D_Motion_Showcase.pptx` with genuine `<p159:morph option="byObject"/>` transitions.
  4. **Global Multilingual Reliability:** Explicit **LTR / RTL / CJK / Indic / BiDi** typography, font slots (`latin`/`ea`/`cs`), layout mirroring, and cursive Morph/typewriter safety rules.
  5. **Structured Agency Intake:** 2-round max interactive discovery interview + Pre-Build Confirmation Brief + Anti-AI-Slop Craft Gate (with fast-track *"use recommended defaults"*).
  6. **Encyclopedic Technique Coverage:** Every single one of the **`222` canonical entries / `378` named techniques** cataloged and routed in [`POWERPOINT_IDEAS_ENCYCLOPEDIA.md`](POWERPOINT_IDEAS_ENCYCLOPEDIA.md).

---

## 3. Complementary Pairing Tip
You do **not** have to choose exclusively: `powerpoint-agent-skills` follows the open **`SKILL.md`** standard, so you can pair its design/motion/storytelling skills directly alongside deterministic CLI tools like `pptc` or programmatic pipelines like `python-pptx` / `PptxGenJS` / `marimo`.
