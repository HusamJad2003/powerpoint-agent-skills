# Token Budget & Context Benchmarks (All 23 PowerPoint Skills)

Measured directly across every file inside `skills/` (`23` `SKILL.md` files, `24` `references/*.md` files, and `1` Python showcase generator `scripts/generate_showcase_deck.py` — **`622,463` bytes total**).

> **Tokenizer Disclosure (Honest Measurement):** Because `tiktoken` / `transformers` are not assumed installed in minimal environments, this report publishes **two transparent, reproducible estimators** computed directly from UTF-8 source text:
> - **`chars / 4` (ceiling)** — conservative upper bound widely used for Markdown + XML/code mixes (English prose typically averages ~4 chars/token; Python/OOXML code packs slightly tighter).
> - **`words × 1.33` (ceiling)** — standard English prose estimator (undercounts dense code/XML punctuation, shown alongside `chars / 4` for full transparency).
> - All numbers are explicitly **estimated tokens**, never claimed as model-specific exact BPE counts.

![Estimated Token Footprint Across All 23 Skills](../assets/overview/token_budget_breakdown.png)
*Chart generated programmatically via Python Pillow (`docs/assets/overview/token_budget_breakdown.png`, not a PowerPoint slide render).*

---

## 1. Progressive Disclosure Context Cost (Real-World Usage)

Because `SKILL.md` agents load **only YAML frontmatter at session startup** and pull full `SKILL.md` bodies + `references/` strictly on demand, carrying all 23 specialist skills costs almost nothing idle:

| Loading Scenario | What Enters Context | Est. Tokens (`chars/4`) | Est. Tokens (`words×1.33`) | Share of `100K` Window | Share of `200K` Window |
| :--- | :--- | ---: | ---: | ---: | ---: |
| **Session Startup (Idle)** | All `23` YAML frontmatter headers (`Discovery`) | **`3,594`** | **`2,325`** | **`3.6%`** | **`1.8%`** |
| **Avg 1-Skill Light Load** | Startup + 1 avg `SKILL.md` body (`+2,203`) | **`5,797`** | **`3,955`** | **`5.8%`** | **`2.9%`** |
| **Avg 1-Skill Full Load** | Startup + 1 avg `SKILL.md` + avg `references/` (`+3,271`) | **`9,068`** | **`6,543`** | **`9.1%`** | **`4.5%`** |
| **3-Skill Executive Deck** | Orchestrator + `scqa` + `data-charts` + `presenter-delivery` (full) | **`22,293`** | **`17,340`** | **`22.3%`** | **`11.1%`** |
| **3-Skill 3D Morph Deck** | Orchestrator + `morph` + `simple-3d` + `creative-typography` (full) | **`26,885`** | **`21,036`** | **`26.9%`** | **`13.4%`** |
| **Markdown Library (All 23)** | Every `SKILL.md` + all `24` `references/*.md` (excl. `.py` script) | **`129,500`** | **`99,341`** | *(never loaded at once)* | `64.8%` |
| **Full Repo Incl. Script** | All Markdown **+** `generate_showcase_deck.py` (`25,312` chars/4) | **`154,812`** | **`112,369`** | *(never loaded at once)* | `77.4%` |

*(Code note: `generate_showcase_deck.py` is punctuation-rich Python OOXML code, so `chars/4` reports `25,312` while `words×1.33` reports `13,028`. Agents invoke the script via shell rather than pasting it into context.)*

---

## 2. Full 23-Skill Estimated Token Table

| # | Skill | Tier | Discovery (`chars/4`) | `SKILL.md` Body | `references/` | `scripts/` | Total (`chars/4`) | Total (`words×1.33`) |
| :-: | :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | `powerpoint-studio-orchestrator` | Standard | `126` | `2,271` | `4,070` | `0` | **`6,467`** | `4,913` |
| 2 | `ppt-ribbon-buttons-and-shortcuts` | Standard | `146` | `2,052` | `3,805` | `0` | **`6,003`** | `4,727` |
| 3 | `ppt-slide-master-and-brand-themes` | Light | `139` | `2,080` | `2,318` | `0` | **`4,537`** | `3,437` |
| 4 | `ppt-consulting-slides-and-scqa` | Light | `145` | `2,034` | `2,104` | `0` | **`4,283`** | `3,182` |
| 5 | `ppt-merge-shapes-and-image-masking` | Light | `148` | `2,156` | `2,514` | `0` | **`4,818`** | `3,580` |
| 6 | `ppt-glassmorphism-neumorphism-and-lighting` | Standard | `137` | `2,381` | `4,257` | `0` | **`6,775`** | `5,338` |
| 7 | `ppt-data-charts-and-infographics` | Deep | `155` | `2,398` | `4,712` | `0` | **`7,265`** | `5,847` |
| 8 | `ppt-simple-3d-motion-graphics` | Deep | `163` | `2,094` | `5,976` | `0` | **`8,233`** | `6,671` |
| 9 | `ppt-morph-transition-mastery` | Deep | `144` | `2,275` | `4,830` | `0` | **`7,249`** | `5,529` |
| 10 | `ppt-parallax-and-infinite-zoom` | Standard | `122` | `1,961` | `3,645` | `0` | **`5,728`** | `4,431` |
| 11 | `ppt-motion-paths-and-looping-animations` | Standard | `154` | `2,170` | `4,261` | `0` | **`6,585`** | `5,280` |
| 12 | `ppt-3d-showcase-deck-generator` | Scripted | `131` | `2,520` | `2,079` | `25,312` | **`30,042`** | `16,278` |
| 13 | `ppt-creative-typography-and-kinetic-text` | Light | `157` | `2,122` | `2,657` | `0` | **`4,936`** | `3,923` |
| 14 | `ppt-multimedia-video-and-mp4-export` | Light | `185` | `2,150` | `2,124` | `0` | **`4,459`** | `3,462` |
| 15 | `ppt-slide-zoom-and-website-navigation` | Standard | `145` | `2,581` | `3,789` | `0` | **`6,515`** | `5,188` |
| 16 | `ppt-interactive-quizzes-and-assessment` | Standard | `141` | `2,536` | `3,176` | `0` | **`5,853`** | `4,471` |
| 17 | `ppt-spinning-wheel-and-3d-games` | Standard | `132` | `2,482` | `3,074` | `0` | **`5,688`** | `4,590` |
| 18 | `ppt-ai-presentation-pipelines` | Standard | `227` | `2,375` | `4,132` | `0` | **`6,734`** | `5,229` |
| 19 | `ppt-python-ooxml-and-vba-automation` | Standard | `151` | `2,319` | `3,794` | `0` | **`6,264`** | `3,926` |
| 20 | `ppt-excel-linked-charts-and-batch-decks` | Light | `194` | `2,004` | `2,284` | `0` | **`4,482`** | `3,245` |
| 21 | `ppt-presenter-delivery-and-speaker-notes` | Light | `173` | `2,082` | `2,023` | `0` | **`4,278`** | `3,398` |
| 22 | `ppt-pitch-decks-and-company-profiles` | Light | `191` | `1,874` | `2,207` | `0` | **`4,272`** | `3,228` |
| 23 | `ppt-mobile-tablet-and-web-decks` | Ultra-Light | `188` | `1,753` | `1,405` | `0` | **`3,346`** | `2,496` |
| **Σ** | **All 23 Skills Total** | — | **`3,594`** | **`50,670`** | **`75,236`** | **`25,312`** | **`154,812`** | **`112,369`** |

### Tier Definitions (`chars / 4` Total)
- **Ultra-Light:** `< 4,000` est. tokens (`1` skill)
- **Light:** `4,000 – 5,000` est. tokens (`8` skills)
- **Standard:** `5,001 – 7,000` est. tokens (`10` skills)
- **Deep:** `7,001 – 9,000` est. tokens (`3` skills)
- **Scripted:** `> 9,000` est. tokens due to bundled Python generator (`1` skill — markdown portion alone is `4,730` est. tokens!)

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
    vals = [math.ceil(len(x) / 4) for x in (fm, body, refs, scr)]
    print(f"{d.name:44s} disc={vals[0]:4d} body={vals[1]:5d} refs={vals[2]:5d} scr={vals[3]:6d} tot={sum(vals):6d}")
```
*(Note: If you have `tiktoken` installed locally, you can swap `math.ceil(len(x) / 4)` with `len(tiktoken.get_encoding("cl100k_base").encode(x))` for exact OpenAI BPE counts.)*
