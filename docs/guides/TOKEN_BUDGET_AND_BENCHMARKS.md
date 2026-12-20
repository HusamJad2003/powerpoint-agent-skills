# Token Budget & Context Benchmarks (v4 Original -> v5 -> v7 Ultra-Lean)

Measured directly across every file inside `skills/` (`23` `SKILL.md` files, `24` `references/*.md` files, and `1` Python showcase generator `scripts/generate_showcase_deck.py`): **`622,463` B (v4) -> `548,198` B (v5) -> `583,324` B (v7, `-6.3%`)** with **zero feature loss** (every prior `SKILL.md` detail was archived verbatim into its primary `references/*.md` file under `<!-- ARCHIVED_FULL_SKILL_DETAILS_V7 -->`, while `scripts/*` stayed untouched).

> **Why True Progressive Disclosure Matters in IDEs:** IDEs with 100+ installed skills hit hard context caps (e.g., `20K` startup tokens) and silently exclude bloated skills. By separating **Startup (`fm`)** -> **Active (`fm+body`)** -> **On-Demand `references/`** -> **Shell `scripts/`**, v7 slashes startup tokens **`-76.0%`** (**`863`** tokens total for all 23 skills, or **`39`** tokens in `-Lean` mode!).
>
> **Tokenizer Disclosure:** Two transparent, reproducible UTF-8 estimators are reported (no `tiktoken` assumed): **`chars / 4`** (`math.ceil(len(x) / 4)`) and **`words × 1.33`** (`math.ceil(len(x.split()) * 1.33)`). All values are **estimated tokens**, never claimed as model-specific BPE counts.

![v7 Ultra-Lean Token Footprint Across All 23 Skills](../assets/overview/token_budget_breakdown.png)
*Chart generated programmatically via Python Pillow (`docs/assets/overview/token_budget_breakdown.png`, not a PowerPoint slide render).*

---

## 1. Layer-by-Layer Context Progression (`v4` -> `v5` -> `v7 Ultra-Lean`)

| Layer / Scenario | Original (v4) `c/4` | v5 Slim `c/4` | **v7 Ultra-Lean `c/4`** | **Δ vs. v4 (`c/4`)** | **v7 (`words×1.33`)** | **Δ vs. v4 (`w×1.33`)** |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **Startup (`-Lean` Orchestrator Only)** | `3,594` | `1,615` | **`39`** | **`-98.9%`** | **`23`** | **`-99.0%`** |
| **Startup Discovery (All 23 YAML)** | `3,594` | `1,615` | **`863`** | **`-76.0%`** | **`491`** | **`-78.9%`** |
| **All 23 `SKILL.md` Bodies** | `50,670` | `32,494` | **`8,496`** | **`-83.2%`** | **`5,505`** | **`-85.3%`** |
| **Avg 1-Skill Active (`fm+body`)** | `2,359` | `1,483` | **`407`** | **`-82.7%`** | **`261`** | **`-84.9%`** |
| **All 23 Active (`fm+body` sum)** | `54,264` | `34,109` | **`9,359`** | **`-82.8%`** | **`5,996`** | **`-84.9%`** |
| **On-Demand `references/` (Archive+Specs)** | `75,236` | `75,236` | **`108,335`** | `+44.0%` | `83,786` | `+40.8%` |
| **Shell `scripts/*.py` (Never Pasted)** | `25,312` | `25,312` | **`25,312`** | `0.0%` | `13,028` | `0.0%` |
| **Full Markdown Library (`fm+body+refs`)** | `129,500` | `109,345` | **`117,694`** | **`-9.1%`** | `89,782` | `-9.6%` |
| **Full Repo Incl. `.py` Script** | `154,812` | `134,657` | **`143,006`** | **`-7.6%`** | `102,810` | `-8.5%` |

*(Note: On-demand `references/` grew from `75,236` -> `108,335` because every unique detail from the v5 `SKILL.md` bodies was archived verbatim into `references/*.md` so zero techniques were lost. Agents load only 1 target reference file when implementing a complex recipe — never all 24 at once!)*

### Real-World Action Token Costs (v7 Ultra-Lean, `chars/4` incl. All-23 Startup)

| User Action | What Enters Context | **v7 `c/4`** | `w×1.33` |
| :--- | :--- | ---: | ---: |
| **Idle Startup (`-Lean` flag)** | `powerpoint-studio-orchestrator` YAML only (22 specialists nested) | **`39`** | `23` |
| **Idle Startup (All 23 Skills)** | All 23 YAML headers (`avg ~38` / skill, max `41`) | **`863`** | `491` |
| **Ribbon / Shortcut Lookup** | Startup + `ppt-ribbon-buttons-and-shortcuts` body | **`1,252`** | `756` |
| **1-Slide SCQA Rewrite** | Startup + `ppt-consulting-slides-and-scqa` body | **`1,215`** | `714` |
| **22-Slide Showcase (Shell Run)** | Startup + `ppt-3d-showcase-deck-generator` body (`.py` runs via shell) | **`1,246`** | `735` |
| **Video-in-Text + MP4 Export** | Startup + `merge-shapes` + `multimedia-video` bodies | **`1,579`** | `968` |
| **Spinning Wheel + Quiz** | Startup + `interactive-quizzes` + `spinning-wheel` bodies | **`1,584`** | `977` |
| **140+ Batch Excel Charts** | Startup + `excel-linked-charts` + `python-ooxml` bodies | **`1,587`** | `960` |
| **12-Slide Exec Deck (Lean Bodies)** | Startup + Orch + `scqa` + `data-charts` + `delivery` bodies | **`2,518`** | `1,546` |
| **3D Morph Deck (Lean Bodies)** | Startup + Orch + `morph` + `simple-3d` + `typography` bodies | **`2,494`** | `1,533` |
| **Arabic RTL Pitch Deck** | Startup + Orch + `pitch-decks` + `slide-master` + RTL protocol | **`3,566`** | `2,331` |
| **Gamma Card Deck** | Startup + Orch + `data-charts` + `GAMMA_STYLE_DIAGRAMS.md` | **`3,621`** | `2,469` |
| **Portable Swarm Mode B (5 Roles)** | Startup + Orch + `PORTABLE_SWARM_PROTOCOL.md` + `scqa` + `data-charts` | **`3,758`** | `2,542` |

*(Companion control files loaded on demand: `AGENTS.md` = **`306`** `c/4` / `165` `w×1.33` (`1,226` B); `PORTABLE_SWARM_PROTOCOL.md` = `1,563` `c/4` (`6,284` B); `GAMMA_STYLE_DIAGRAMS.md` = `2,013` `c/4` (`8,153` B).)*

---

## 2. Full 23-Skill Table — Separating Startup, Active, On-Demand & Shell

| # | Skill | Startup `fm` (v4 -> v5 -> **v7**) | Body (v4 -> v5 -> **v7**) | **Active `fm+body` (`w×1.33`)** | On-Demand `refs/` | Shell `scripts/` | MD Total |
| :-: | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | `powerpoint-studio-orchestrator` | `126 -> 71 ->` **`39`** | `2,271 -> 1,191 ->` **`582`** | **`621`** (`352`) | `5,283` | `0` | `5,904` |
| 2 | `ppt-ribbon-buttons-and-shortcuts` | `146 -> 68 ->` **`35`** | `2,052 -> 1,386 ->` **`389`** | **`424`** (`288`) | `5,217` | `0` | `5,641` |
| 3 | `ppt-slide-master-and-brand-themes` | `139 -> 69 ->` **`38`** | `2,080 -> 1,281 ->` **`371`** | **`409`** (`261`) | `3,625` | `0` | `4,034` |
| 4 | `ppt-consulting-slides-and-scqa` | `145 -> 67 ->` **`37`** | `2,034 -> 1,186 ->` **`352`** | **`389`** (`246`) | `3,316` | `0` | `3,705` |
| 5 | `ppt-merge-shapes-and-image-masking` | `148 -> 70 ->` **`38`** | `2,156 -> 1,326 ->` **`366`** | **`404`** (`257`) | `3,866` | `0` | `4,270` |
| 6 | `ppt-glassmorphism-neumorphism-and-lighting` | `137 -> 69 ->` **`39`** | `2,381 -> 1,523 ->` **`354`** | **`393`** (`257`) | `5,806` | `0` | `6,199` |
| 7 | `ppt-data-charts-and-infographics` | `155 -> 73 ->` **`36`** | `2,398 -> 1,544 ->` **`374`** | **`410`** (`262`) | `6,282` | `0` | `6,692` |
| 8 | `ppt-simple-3d-motion-graphics` | `163 -> 65 ->` **`34`** | `2,094 -> 1,273 ->` **`341`** | **`375`** (`261`) | `7,275` | `0` | `7,650` |
| 9 | `ppt-morph-transition-mastery` | `144 -> 75 ->` **`38`** | `2,275 -> 1,409 ->` **`350`** | **`388`** (`241`) | `6,265` | `0` | `6,653` |
| 10 | `ppt-parallax-and-infinite-zoom` | `122 -> 67 ->` **`37`** | `1,961 -> 1,164 ->` **`353`** | **`390`** (`254`) | `4,835` | `0` | `5,225` |
| 11 | `ppt-motion-paths-and-looping-animations` | `154 -> 70 ->` **`39`** | `2,170 -> 1,316 ->` **`354`** | **`393`** (`259`) | `5,603` | `0` | `5,996` |
| 12 | `ppt-3d-showcase-deck-generator` | `131 -> 71 ->` **`36`** | `2,520 -> 1,634 ->` **`383`** | **`419`** (`267`) | `3,739` | `25,312` | `4,158` |
| 13 | `ppt-creative-typography-and-kinetic-text` | `157 -> 75 ->` **`41`** | `2,122 -> 1,468 ->` **`358`** | **`399`** (`252`) | `4,153` | `0` | `4,552` |
| 14 | `ppt-multimedia-video-and-mp4-export` | `185 -> 70 ->` **`37`** | `2,150 -> 1,520 ->` **`350`** | **`387`** (`262`) | `3,672` | `0` | `4,059` |
| 15 | `ppt-slide-zoom-and-website-navigation` | `145 -> 70 ->` **`38`** | `2,581 -> 1,696 ->` **`362`** | **`400`** (`267`) | `5,511` | `0` | `5,911` |
| 16 | `ppt-interactive-quizzes-and-assessment` | `141 -> 76 ->` **`40`** | `2,536 -> 1,603 ->` **`365`** | **`405`** (`247`) | `4,805` | `0` | `5,210` |
| 17 | `ppt-spinning-wheel-and-3d-games` | `132 -> 68 ->` **`35`** | `2,482 -> 1,599 ->` **`356`** | **`391`** (`275`) | `4,699` | `0` | `5,090` |
| 18 | `ppt-ai-presentation-pipelines` | `227 -> 72 ->` **`36`** | `2,375 -> 1,523 ->` **`381`** | **`417`** (`254`) | `5,682` | `0` | `6,099` |
| 19 | `ppt-python-ooxml-and-vba-automation` | `151 -> 66 ->` **`36`** | `2,319 -> 1,453 ->` **`339`** | **`375`** (`224`) | `5,273` | `0` | `5,648` |
| 20 | `ppt-excel-linked-charts-and-batch-decks` | `194 -> 78 ->` **`41`** | `2,004 -> 1,373 ->` **`385`** | **`426`** (`273`) | `3,685` | `0` | `4,111` |
| 21 | `ppt-presenter-delivery-and-speaker-notes` | `173 -> 68 ->` **`39`** | `2,082 -> 1,512 ->` **`347`** | **`386`** (`251`) | `3,562` | `0` | `3,948` |
| 22 | `ppt-pitch-decks-and-company-profiles` | `191 -> 70 ->` **`39`** | `1,874 -> 1,270 ->` **`361`** | **`400`** (`249`) | `3,505` | `0` | `3,905` |
| 23 | `ppt-mobile-tablet-and-web-decks` | `188 -> 67 ->` **`35`** | `1,753 -> 1,244 ->` **`323`** | **`358`** (`237`) | `2,676` | `0` | `3,034` |
| **Σ** | **All 23 Skills Total** | `3,594 -> 1,615 ->` **`863`** | `50,670 -> 32,494 ->` **`8,496`** | **`9,359`** (`5,996`) | **`108,335`** | **`25,312`** | **`117,694`** |

---

## 3. Reproducing These Exact Numbers

```python
import pathlib, re, math
skills = sorted(p for p in pathlib.Path("skills").iterdir() if p.is_dir())
for d in skills:
    sm = (d / "SKILL.md").read_text(encoding="utf-8")
    fm, body = re.match(r"^(---\r?\n.*?\r?\n---\r?\n)(.*)$", sm, re.S).groups()
    refs = "".join(p.read_text(encoding="utf-8") for p in sorted((d / "references").rglob("*.md"))) if (d / "references").exists() else ""
    scr  = "".join(p.read_text(encoding="utf-8") for p in sorted((d / "scripts").rglob("*.py"))) if (d / "scripts").exists() else ""
    c4 = [math.ceil(len(x) / 4) for x in (fm, body, refs, scr)]
    print(f"{d.name:44s} fm={c4[0]:2d} body={c4[1]:3d} active={c4[0]+c4[1]:3d} refs={c4[2]:4d} scr={c4[3]:5d}")
```
