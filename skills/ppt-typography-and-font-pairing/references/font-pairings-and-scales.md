# Font Pairings, Modular Type Scales, Spacing & OOXML Embedding

Deep craft reference for **`ppt-typography-and-font-pairing`**. Focuses on **static editorial readability, multilingual pairing matrices, modular `pt` math, and zero-reflow cross-platform embedding**.

> **Scope Distinction:** Use this skill for deck-wide typography systems, body copy, KPI numerals, tables, and multilingual pairing. For *animated* Neon Glow, Glitch, Typewriter, Cyber Swivel, or Split-Crop motion titles, route to **`ppt-creative-typography-and-kinetic-text`**.

---

## 1. Twelve Verified Display + Body + Mono Font Pairings

Stick to a **2-family ceiling** (plus optional Mono strictly for KPI tables, tickers, or code). Cross-check licensing and cloud availability before distribution.

### A. LTR Pairings (Latin, Cyrillic, Greek)
| # | Archetype | Display (Headlines) | Body (Copy & UI) | Mono (Data / Code) | Character & Tone |
| :-: | :--- | :--- | :--- | :--- | :--- |
| 1 | **Editorial Swiss** | `Plus Jakarta Sans` (Bold) | `Inter` (Regular/Med) | `JetBrains Mono` | Crisp, modern, product & research decks |
| 2 | **Executive Corporate** | `Segoe UI Semibold` | `Segoe UI` | `Cascadia Mono` | Zero-reflow on Windows/M365 corporate laptops |
| 3 | **Consulting Authority** | `Georgia` (Bold) | `Aptos` / `Calibri` | `Consolas` | Editorial gravitas + crisp SCQA legibility |
| 4 | **AI / Tech SaaS** | `Space Grotesk` (SemiBold) | `IBM Plex Sans` | `IBM Plex Mono` | Technical precision, engineered clarity |
| 5 | **Luxury & Architecture** | `Playfair Display` (SemiBold) | `DM Sans` | `IBM Plex Mono` | High-contrast serif drama + calm sans body |
| 6 | **Education & Nonprofit** | `Merriweather` (Bold) | `Source Sans 3` | `Fira Code` | Warm, approachable, high x-height reading |

### B. Arabic RTL & Bilingual (Arabic + English) Pairings
Set paragraph `rtl="1"` and populate `<a:cs>` explicitly alongside `<a:latin>`!

| # | Archetype | Display (`<a:cs>` / `<a:latin>`) | Body (`<a:cs>` / `<a:latin>`) | Mono | Why It Works |
| :-: | :--- | :--- | :--- | :--- | :--- |
| 7 | **Modern Corporate AR/EN** | `Dubai` (Bold) | `Dubai` (Regular) | `Consolas` | Built into Windows/M365; matched Arabic-Latin metrics |
| 8 | **Editorial / Media AR/EN** | `Cairo` (Bold) | `IBM Plex Sans Arabic` | `IBM Plex Mono` | Punchy geometric headlines + crisp analytical body |
| 9 | **SaaS / Startup AR/EN** | `Tajawal` (Bold) | `Tajawal` (Regular/Med) | `JetBrains Mono` | Clean open counters, zero-cost Google Font |
| 10 | **Legal / Academic AR/EN** | `Noto Naskh Arabic` (Bold) | `IBM Plex Sans Arabic` | `IBM Plex Mono` | Traditional authoritative Naskh + clean modern footnotes |

### C. CJK & Indic Pairings
Populate `<a:ea>` for CJK and `<a:cs>` for Indic Abugidas; increase line height to `1.35–1.55×`!

| # | Script Family | Display | Body | Mono | Cross-Platform Note |
| :-: | :--- | :--- | :--- | :--- | :--- |
| 11 | **Japanese / Chinese (CJK)** | `Noto Sans JP` / `Noto Sans SC` (Bold) | `Yu Gothic` / `Microsoft YaHei` (or `Noto Sans JP/SC`) | `IBM Plex Mono` | Match weights natively; avoid faux-bold on dense kanji |
| 12 | **Hindi / Devanagari (Indic)** | `Noto Sans Devanagari` (Bold) | `Noto Sans Devanagari` (Regular) | `JetBrains Mono` | Add `+0.10"` top/bottom text box padding for matras |

---

## 2. Modular Type Scales for `16:9` Slides (`13.333" × 7.5"`)

Build every slide's hierarchy mathematically from a **`14 pt` base body size** (floor: **`12 pt`** only for tables/footers on dense desktop decks; **`16–18 pt`** base for large auditorium projection).

| Slide Role | Step | Minor Third (`1.200`) | Major Third (`1.250`) | Perfect Fourth (`1.333`) | Aug Fourth (`1.414`) | Recommended Usage |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Footnote / Source** | `-2` | `9.7 pt` → `10 pt` | `9.0 pt` → `10 pt` | `7.9 pt` → `9 pt` | `7.0 pt` → `9 pt` | Legal, slide #, citation (never `< 9 pt`) |
| **Label / Eyebrow** | `-1` | `11.7 pt` → `12 pt` | `11.2 pt` → `11 pt` | `10.5 pt` → `11 pt` | `9.9 pt` → `10 pt` | Uppercase pill tags, chart axis labels |
| **Body Copy (Base)** | `0` | **`14 pt`** | **`14 pt`** | **`14 pt`** | **`14 pt`** | Core bullets, prose, table values |
| **Lead / Subhead** | `+1` | `16.8 pt` → `17 pt` | `17.5 pt` → `18 pt` | `18.7 pt` → `19 pt` | `19.8 pt` → `20 pt` | Card titles, sub-headings |
| **Section / Action Title** | `+2` | `20.2 pt` → `20 pt` | `21.9 pt` → `22 pt` | `24.9 pt` → `25 pt` | `28.0 pt` → `28 pt` | Slide Action Title (1–2 lines max) |
| **Cover / Divider H1** | `+3` | `24.2 pt` → `24 pt` | `27.3 pt` → `28 pt` | `33.2 pt` → `34 pt` | `39.6 pt` → `40 pt` | Chapter openers, hero statements |
| **KPI Hero Numeral** | `+4` | `29.0 pt` → `32 pt` | `34.2 pt` → `36 pt` | `44.2 pt` → `44 pt` | `56.0 pt` → `56 pt` | Big stat callout (tabular numerals!) |

**Which Ratio to Pick:**
- **`1.200` (Minor Third):** Dense financial/executive print packs where information sits closer together.
- **`1.250` (Major Third):** Sweet spot for most board, consulting, and client pitch decks (**default recommendation**).
- **`1.333` (Perfect Fourth):** Editorial keynotes and visual storytelling decks needing `>= 2.0×` title-to-body pop.
- **`1.414` (Augmented Fourth):** Dramatic covers, product launches, and auditorium stage decks.

---

## 3. Leading, Tracking, Measure & Scannability

| Parameter | Latin / Cyrillic | Arabic RTL (with/without Tashkeel) | CJK / Indic | PowerPoint Control |
| :--- | :---: | :---: | :---: | :--- |
| **Line Height (Body)** | `1.15–1.35×` | `1.25–1.40×` (`1.45×` w/ tashkeel) | `1.35–1.55×` | `Paragraph > Line spacing > Multiple` |
| **Line Height (Display Title)** | `1.05–1.15×` | `1.15–1.25×` | `1.20–1.30×` | Prevents double-line title drift |
| **Tracking — Big Headlines** | `-0.02em` (`-0.5` to `-1.5 pt` @ `40 pt`) | **`0em` (never tighten!)** | `0em` | `Font > Character Spacing > Condensed` |
| **Tracking — Uppercase Eyebrow** | `+0.08em` (`+1.0` to `+1.5 pt` @ `11 pt`) | **`0em` (no Arabic uppercase/spacing!)** | `0` to `+0.02em` | `Font > Character Spacing > Expanded` |
| **Line Measure (Width)** | `45–75` chars/line | `38–60` chars/line | `18–32` glyphs/line | Narrow text boxes beat full-width walls |
| **Space After Paragraph** | `6–10 pt` | `8–12 pt` | `8–12 pt` | Never spam double `Enter` returns! |

**Scannability Rules:**
- **Action Titles:** Max **`14 words`** (2 lines max), stating the *takeaway*, not just the topic (e.g., *"APAC renewals rose 18% after onboarding cut setup to 4 days"*).
- **5×5 Guardrail:** Max ~5 bullets per block, ~5–8 words per bullet when projecting live.
- **Bold Lead-Ins:** Bold the first 2–4 semantic words of each bullet so executives grasp the slide in **3 seconds**.
- **Tabular Numerals:** Enable lining tabular numbers (or use `Inter` / `IBM Plex` / `Aptos`) inside financial tables and KPI columns so decimals align vertically.
- **No Fake Bold / Italics on Arabic:** Never apply faux *italic* slant to Arabic text or synthetic bold to thin Arabic fonts lacking a native `Bold` weight.

---

## 4. Font Embedding & Cross-Platform Fallback Traps

| Strategy | Pros | Risks & Traps | When to Use |
| :--- | :--- | :--- | :--- |
| **Embed Fonts in `.pptx`** (`File > Options > Save > Embed fonts in the file`) | Preserves exact custom typography offline | Adds `2–15 MB` per deck; fails silently if font license blocks embedding (`No-embed`); macOS PowerPoint supports embedding only in newer M365 builds | External client handoffs using licensed custom fonts |
| **Embed Characters Only** vs **Embed All Characters** | Smaller file size | Recipient cannot type new letters without fallback glyph glitches! Use **Embed ALL characters** for editable templates | Read-only showcase vs. `.potx` templates |
| **M365 Cloud Fonts** (`Aptos`, `Segoe UI`, `Aptos Display`, `Dubai`) | Tiny files; zero missing-font warnings across modern M365 | LibreOffice headless & older PowerPoint 2016 substitute them with `Liberation`/`DejaVu` → metric reflow! | Internal M365 organizations |
| **Open Google Fonts** (`Inter`, `IBM Plex`, `Cairo`, `Noto Sans`) | Free, legal embedding, predictable Linux/LibreOffice renders | Recipient needs font installed or embedded for native Desktop editing | Cross-platform teams, PDF pipelines, open repos |

**Pre-Delivery Check:** Always export to **PDF** (`File > Save As > PDF`) or open on a second machine/LibreOffice viewer to verify zero unexpected line-wraps, clipped descenders, or missing glyphs (tofu boxes `□`).

---

## 5. OOXML Tri-Slot Font Mapping & `python-pptx` Helper

PowerPoint resolves every run's font by script slot (`<a:latin>`, `<a:ea>`, `<a:cs>`). Setting only `run.font.name` in `python-pptx` sets `<a:latin>` **only** — leaving Arabic/Hebrew/Hindi (`cs`) and Chinese/Japanese/Korean (`ea`) on broken fallback fonts!

### Theme-Level XML (`ppt/theme/theme1.xml`)
```xml
<a:fontScheme name="Editorial Multilingual">
  <a:majorFont>
    <a:latin typeface="Plus Jakarta Sans"/>
    <a:ea typeface="Noto Sans JP"/>
    <a:cs typeface="Cairo"/>
  </a:majorFont>
  <a:minorFont>
    <a:latin typeface="Inter"/>
    <a:ea typeface="Noto Sans JP"/>
    <a:cs typeface="IBM Plex Sans Arabic"/>
  </a:minorFont>
</a:fontScheme>
```

### Run-Level `python-pptx` Helper (Sets All 3 Slots Safely)
```python
from lxml import etree
from pptx.util import Pt

A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"

def set_run_fonts(run, latin: str, ea: str = None, cs: str = None,
                  size_pt: float = 14, bold: bool = False, lang: str = "en-US"):
    """Populate <a:latin>, <a:ea>, and <a:cs> explicitly to prevent fallback reflow."""
    run.font.name = latin
    run.font.size = Pt(size_pt)
    run.font.bold = bold
    rPr = run._r.get_or_add_rPr()
    rPr.set("lang", lang)

    for tag, face in (("ea", ea), ("cs", cs)):
        if face:
            el = rPr.find(f"{{{A_NS}}}{tag}")
            if el is None:
                el = etree.SubElement(rPr, f"{{{A_NS}}}{tag}")
            el.set("typeface", face)

# Example: Arabic/English bilingual slide heading
# set_run_fonts(run, latin="Plus Jakarta Sans", ea="Noto Sans JP", cs="Cairo", size_pt=24, bold=True, lang="ar-SA")
```

> **Cross-Link:** For animated `byChar` / `byWord` kinetic motion guards (and why `byChar` breaks connected Arabic/Indic glyphs), check **`ppt-creative-typography-and-kinetic-text`** and **`skills/powerpoint-studio-orchestrator/references/global-language-typography-matrix.md`**.
