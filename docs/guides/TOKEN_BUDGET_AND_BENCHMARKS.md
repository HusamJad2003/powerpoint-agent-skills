# Token Budget & Context Benchmarks (v4 Original -> v5 -> v7.1 Ultra-Lean, 26 Skills)

Measured directly across every file inside `skills/` (**`26`** `SKILL.md` files, **`27`** `references/*.md` files, and `1` Python showcase generator `scripts/generate_showcase_deck.py`): **`621,384` bytes total** across **`1` Orchestrator + `25` Specialists** (added 3 new Domain 1 craft skills: `color-theory-and-palettes`, `typography-and-font-pairing`, `layout-grids-and-visual-hierarchy`) with **zero feature loss**!

> **True Progressive Disclosure (IDE-Safe):** Even *after* adding **3 rich new design-craft skills (`23 -> 26`)**, all 26 YAML headers total only **`984`** est. tokens (**`-72.6%`** vs. the original 23-skill v4 baseline of `3,594`!) — or **`39`** tokens (**`-98.9%`**) in `-Lean` mode!
>
> **Tokenizer Disclosure:** Two transparent, reproducible UTF-8 estimators (no `tiktoken` assumed): **`chars / 4`** (`math.ceil(len(x) / 4)`) and **`words × 1.33`** (`math.ceil(len(x.split()) * 1.33)`). All values are **estimated tokens**, never claimed as model-specific BPE counts.

![v7.1 Ultra-Lean Startup and Active Token Footprint Across All 26 Skills](../assets/overview/token_budget_breakdown.png)
*Chart generated programmatically via Python Pillow (`docs/assets/overview/token_budget_breakdown.png`, light editorial theme, not a PowerPoint slide render).*

---

## 1. Layer-by-Layer Progression (`v4 [23]` -> `v5 [23]` -> `v7.1 [26 Skills]`)

| Layer / Scenario | v4 Original (23) `c/4` | v5 Slim (23) `c/4` | **v7.1 Ultra-Lean (26) `c/4`** | **Δ vs. v4 (`c/4`)** | **v7.1 (`words×1.33`)** |
| :--- | ---: | ---: | ---: | ---: | ---: |
| **Startup (`-Lean` Orchestrator Only)** | `3,594` | `1,615` | **`39`** | **`-98.9%`** | **`23`** |
| **Startup Discovery (All YAML Headers)** | `3,594` | `1,615` | **`984`** | **`-72.6%`** | **`555`** |
| **All `SKILL.md` Bodies** | `50,670` | `32,494` | **`9,591`** | **`-81.1%`** | **`6,219`** |
| **Avg 1-Skill Active (`fm+body`)** | `2,359` | `1,483` | **`407`** | **`-82.7%`** | **`261`** |
| **All Active (`fm+body` sum)** | `54,264` | `34,109` | **`10,575`** | **`-80.5%`** | **`6,774`** |
| **On-Demand `references/` (`27` files)** | `75,236` | `75,236` | **`116,566`** | *(loaded 1 at a time)* | `90,834` |
| **Shell `scripts/*.py` (Never Pasted)** | `25,312` | `25,312` | **`25,312`** | `0.0%` | `13,028` |
| **Full Markdown Library (`fm+body+refs`)** | `129,500` | `109,345` | **`127,141`** | **`-1.8%`** | `97,608` |
| **Full Repo Incl. `.py` Script** | `154,812` | `134,657` | **`152,453`** | **`-1.5%`** | `110,636` |

*(Companion control files loaded on demand: `AGENTS.md` = **`316`** `c/4` / `172` `w×1.33` (`1,264` B); `PORTABLE_SWARM_PROTOCOL.md` = `1,563` `c/4` (`6,284` B); `GAMMA_STYLE_DIAGRAMS.md` = `2,013` `c/4` (`8,153` B). Note: all v5 `SKILL.md` bodies were archived verbatim into their primary `references/*.md` under `<!-- ARCHIVED_FULL_SKILL_DETAILS_V7 -->`.)*

---

## 2. Full 26-Skill Table — Separating Startup, Active, On-Demand & Shell

| # | Skill | Startup `fm` (v4 -> v5 -> **v7.1**) | Body (v4 -> v5 -> **v7.1**) | **Active `fm+body` (`w×1.33`)** | On-Demand `refs/` | Shell `scripts/` | MD Total |
| :-: | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | `powerpoint-studio-orchestrator` | `126 -> 71 ->` **`39`** | `2,271 -> 1,191 ->` **`608`** | **`647`** (`361`) | `5,333` | `0` | `5,980` |
| 2 | `ppt-ribbon-buttons-and-shortcuts` | `146 -> 68 ->` **`35`** | `2,052 -> 1,386 ->` **`389`** | **`424`** (`288`) | `5,217` | `0` | `5,641` |
| 3 | `ppt-slide-master-and-brand-themes` | `139 -> 69 ->` **`38`** | `2,080 -> 1,281 ->` **`371`** | **`409`** (`261`) | `3,625` | `0` | `4,034` |
| 4 | `ppt-consulting-slides-and-scqa` | `145 -> 67 ->` **`37`** | `2,034 -> 1,186 ->` **`352`** | **`389`** (`246`) | `3,316` | `0` | `3,705` |
| 5 | `ppt-merge-shapes-and-image-masking` | `148 -> 70 ->` **`38`** | `2,156 -> 1,326 ->` **`366`** | **`404`** (`257`) | `3,866` | `0` | `4,270` |
| 6 | `ppt-glassmorphism-neumorphism-and-lighting` | `137 -> 69 ->` **`39`** | `2,381 -> 1,523 ->` **`354`** | **`393`** (`257`) | `5,806` | `0` | `6,199` |
| 7 | `ppt-data-charts-and-infographics` | `155 -> 73 ->` **`36`** | `2,398 -> 1,544 ->` **`374`** | **`410`** (`262`) | `6,282` | `0` | `6,692` |
| 8 | `ppt-color-theory-and-palettes` | `NEW ->` **`40`** | `NEW ->` **`336`** | **`376`** (`249`) | `3,136` | `0` | `3,512` |
| 9 | `ppt-typography-and-font-pairing` | `NEW ->` **`40`** | `NEW ->` **`380`** | **`420`** (`259`) | `2,622` | `0` | `3,042` |
| 10 | `ppt-layout-grids-and-visual-hierarchy` | `NEW ->` **`41`** | `NEW ->` **`353`** | **`394`** (`261`) | `2,423` | `0` | `2,817` |
| 11 | `ppt-simple-3d-motion-graphics` | `163 -> 65 ->` **`34`** | `2,094 -> 1,273 ->` **`341`** | **`375`** (`261`) | `7,275` | `0` | `7,650` |
| 12 | `ppt-morph-transition-mastery` | `144 -> 75 ->` **`38`** | `2,275 -> 1,409 ->` **`350`** | **`388`** (`241`) | `6,265` | `0` | `6,653` |
| 13 | `ppt-parallax-and-infinite-zoom` | `122 -> 67 ->` **`37`** | `1,961 -> 1,164 ->` **`353`** | **`390`** (`254`) | `4,835` | `0` | `5,225` |
| 14 | `ppt-motion-paths-and-looping-animations` | `154 -> 70 ->` **`39`** | `2,170 -> 1,316 ->` **`354`** | **`393`** (`259`) | `5,603` | `0` | `5,996` |
| 15 | `ppt-3d-showcase-deck-generator` | `131 -> 71 ->` **`36`** | `2,520 -> 1,634 ->` **`383`** | **`419`** (`267`) | `3,739` | `25,312` | `4,158` |
| 16 | `ppt-creative-typography-and-kinetic-text` | `157 -> 75 ->` **`41`** | `2,122 -> 1,468 ->` **`358`** | **`399`** (`252`) | `4,153` | `0` | `4,552` |
| 17 | `ppt-multimedia-video-and-mp4-export` | `185 -> 70 ->` **`37`** | `2,150 -> 1,520 ->` **`350`** | **`387`** (`262`) | `3,672` | `0` | `4,059` |
| 18 | `ppt-slide-zoom-and-website-navigation` | `145 -> 70 ->` **`38`** | `2,581 -> 1,696 ->` **`362`** | **`400`** (`267`) | `5,511` | `0` | `5,911` |
| 19 | `ppt-interactive-quizzes-and-assessment` | `141 -> 76 ->` **`40`** | `2,536 -> 1,603 ->` **`365`** | **`405`** (`247`) | `4,805` | `0` | `5,210` |
| 20 | `ppt-spinning-wheel-and-3d-games` | `132 -> 68 ->` **`35`** | `2,482 -> 1,599 ->` **`356`** | **`391`** (`275`) | `4,699` | `0` | `5,090` |
| 21 | `ppt-ai-presentation-pipelines` | `227 -> 72 ->` **`36`** | `2,375 -> 1,523 ->` **`381`** | **`417`** (`254`) | `5,682` | `0` | `6,099` |
| 22 | `ppt-python-ooxml-and-vba-automation` | `151 -> 66 ->` **`36`** | `2,319 -> 1,453 ->` **`339`** | **`375`** (`224`) | `5,273` | `0` | `5,648` |
| 23 | `ppt-excel-linked-charts-and-batch-decks` | `194 -> 78 ->` **`41`** | `2,004 -> 1,373 ->` **`385`** | **`426`** (`273`) | `3,685` | `0` | `4,111` |
| 24 | `ppt-presenter-delivery-and-speaker-notes` | `173 -> 68 ->` **`39`** | `2,082 -> 1,512 ->` **`347`** | **`386`** (`251`) | `3,562` | `0` | `3,948` |
| 25 | `ppt-pitch-decks-and-company-profiles` | `191 -> 70 ->` **`39`** | `1,874 -> 1,270 ->` **`361`** | **`400`** (`249`) | `3,505` | `0` | `3,905` |
| 26 | `ppt-mobile-tablet-and-web-decks` | `188 -> 67 ->` **`35`** | `1,753 -> 1,244 ->` **`323`** | **`358`** (`237`) | `2,676` | `0` | `3,034` |
| **Σ** | **All 26 Skills Total** | `3,594 [23] ->` **`984`** | `50,670 [23] ->` **`9,591`** | **`10,575`** (`6,774`) | **`116,566`** | **`25,312`** | **`127,141`** |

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
