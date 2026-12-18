# Global Language, Script & Typography Matrix

Technical reference for executing **Power Skills Hub** natively across world languages inside PowerPoint, `python-pptx`/OOXML, Power BI, Excel, and written reports.

---

## 1. Script Family Reference Table

| Script Group | BCP-47 Examples | Direction | `<a:latin>` Font | `<a:ea>` Font | `<a:cs>` Font | Line Height | Morph Rule |
| :--- | :--- | :---: | :--- | :--- | :--- | :---: | :--- |
| **Latin (Western & Extended)** | `en-US`, `en-GB`, `es-ES`, `fr-FR`, `de-DE`, `pt-BR`, `it-IT`, `nl-NL`, `pl-PL`, `tr-TR`, `vi-VN` | LTR (`rtl="0"`) | `Segoe UI` / `Aptos` / `Inter` | — | — | `1.15–1.25x` | `byObject`, `byWord`, `byChar` |
| **Cyrillic & Greek** | `ru-RU`, `uk-UA`, `bg-BG`, `sr-RS`, `el-GR` | LTR (`rtl="0"`) | `Segoe UI` / `Noto Sans` / `Aptos` | — | — | `1.15–1.25x` | `byObject`, `byWord`, `byChar` |
| **Arabic Script (Cursive RTL)** | `ar-SA`, `ar-EG`, `ar-AE`, `fa-IR`, `ur-PK`, `ps-AF` | RTL (`rtl="1"`) | `Segoe UI` | — | `Segoe UI` / `IBM Plex Sans Arabic` / `Cairo` / `Noto Naskh Arabic` | `1.25–1.40x` | **`byObject` / `byWord` ONLY** (never `byChar`) |
| **Hebrew Script (RTL)** | `he-IL`, `yi-001` | RTL (`rtl="1"`) | `Segoe UI` | — | `Segoe UI` / `Heebo` / `Noto Sans Hebrew` | `1.20–1.30x` | `byObject` / `byWord` preferred |
| **Simplified Chinese** | `zh-CN`, `zh-SG` | LTR (`rtl="0"`) | `Segoe UI` | `Microsoft YaHei` / `Noto Sans SC` | — | `1.40–1.55x` | `byObject` (preferred) |
| **Traditional Chinese** | `zh-TW`, `zh-HK` | LTR (`rtl="0"`) | `Segoe UI` | `Microsoft JhengHei` / `Noto Sans TC` | — | `1.40–1.55x` | `byObject` (preferred) |
| **Japanese** | `ja-JP` | LTR (`rtl="0"`) | `Segoe UI` | `Yu Gothic` / `Meiryo` / `Noto Sans JP` | — | `1.40–1.55x` | `byObject` (preferred) |
| **Korean** | `ko-KR` | LTR (`rtl="0"`) | `Segoe UI` | `Malgun Gothic` / `Noto Sans KR` | — | `1.35–1.50x` | `byObject` / `byWord` |
| **Indic Abugidas** | `hi-IN`, `bn-BD`, `ta-IN`, `te-IN`, `mr-IN` | LTR (`rtl="0"`) | `Segoe UI` | — | `Nirmala UI` / `Noto Sans Devanagari` / `Noto Sans Tamil` | `1.35–1.55x` | **`byObject` ONLY** (preserve conjuncts) |
| **Thai & SE Asian Scripts** | `th-TH`, `lo-LA`, `km-KH`, `my-MM` | LTR (`rtl="0"`) | `Segoe UI` | — | `Leelawadee UI` / `Noto Sans Thai` | `1.40–1.60x` | **`byObject` ONLY** (protect tone marks) |

> **Cross-Platform Tip:** If the deliverable will be opened on both Windows and macOS/Linux (e.g., LibreOffice headless preview or cloud web viewers), prefer open-licensed Google Fonts (`Noto Sans`, `Noto Sans Arabic`, `Noto Sans SC/TC/JP/KR`, `IBM Plex Sans`) or explicitly test font embedding (`Save > Options > Embed fonts in the file` inside PowerPoint Desktop).

---

## 2. OOXML Shaping Snippets (PowerPoint / `python-pptx`)

### 2.1 Theme Font Scheme — Populating All Three Slots
In `ppt/theme/theme1.xml`, populate `latin`, `ea`, and `cs` under both `<a:majorFont>` (headings) and `<a:minorFont>` (body):

```xml
<a:minorFont>
  <a:latin typeface="Segoe UI"/>
  <a:ea typeface="Noto Sans SC"/>
  <a:cs typeface="IBM Plex Sans Arabic"/>
</a:minorFont>
```

### 2.2 RTL Paragraph & Run Properties (`python-pptx` / `lxml`)
Set `rtl="1"` and `algn="r"` on `<a:pPr>`, plus explicit `lang` and `<a:cs>` font on `<a:rPr>`:

```xml
<a:p>
  <a:pPr algn="r" rtl="1"/>
  <a:r>
    <a:rPr lang="ar-SA" sz="1800" b="1" dirty="0">
      <a:latin typeface="Segoe UI"/>
      <a:cs typeface="IBM Plex Sans Arabic"/>
    </a:rPr>
    <a:t><!-- Localized RTL headline text --></a:t>
  </a:r>
</a:p>
```

### 2.3 Explicit LTR Reset for Mixed Technical Snippets
When placing English code, DAX, URLs, or model identifiers inside an RTL slide, wrap them in a dedicated LTR paragraph (`rtl="0" algn="l"`) or isolate inline runs with Unicode directional isolates:

- **LRI (Left-to-Right Isolate):** `\u2066`
- **RLI (Right-to-Left Isolate):** `\u2067`
- **PDI (Pop Directional Isolate):** `\u2069`

Example pattern for inline mixed text: `\u2066DIVIDE(SUM(Sales[Revenue]), Sales[Target])\u2069`.

### 2.4 ASCII-Safe Morph Object Naming
Always assign pure-ASCII `!!` shape names for Morph matching even when visible slide copy is non-Latin:

```text
!!nav_sidebar_bg
!!wave_indicator
!!card_01_front
!!card_01_back
!!gauge_needle_01
```

---

## 3. Mirroring Checklist for RTL Decks, Dashboards & Workbooks

| UI / Layout Element | LTR Placement | RTL Mirrored Placement |
| :--- | :--- | :--- |
| **Vertical Navigation / Sidebar** | Left edge (`x = 0`) | Right edge (`x = slide_w - nav_w`) |
| **Accordion Folder Spines** | Anchor left → expand right | Anchor right → expand left |
| **Sliding Drawer Mask Rail** | Right rail pulls drawers leftward (or left → right) | Mirror pill rail & exit vector so drawers open toward reading center |
| **Logo & Slide Title Alignment** | Title left, logo right (or top-left brand bar) | Title right, logo left (or top-right brand bar) |
| **Sequential Process / Timeline** | Step `1` left → Step `N` right | Step `1` right → Step `N` left |
| **Directional Icons (Arrows / Chevrons)** | Forward `→` / Back `←` | Forward `←` / Back `→` (do **not** mirror clocks, checkmarks, or playback media glyphs) |
| **KPI Card Icon & Number Pair** | Icon left, number/label right-adjacent | Icon right, number/label left-adjacent |
| **Excel Worksheet Anchor** | Column `A` on left (`DisplayRightToLeft = False`) | Column `A` on right (`DisplayRightToLeft = True`) |
| **Power BI Slicer Drawer** | Slide-out from left or top-right button | Slide-out from right with right-aligned filter headers |

---

## 4. CJK & Indic Layout Adjustment Rules

1. **Line Height:** Bump `p.line_spacing` from `1.15` to `1.40–1.55` for CJK, Thai, and Indic scripts so stacked marks and dense glyphs breathe cleanly.
2. **Text Box Margins:** Add `+0.08"` to `+0.15"` top/bottom padding for Thai, Hindi, Bengali, and Tamil titles to prevent ascender/vowel clipping on export.
3. **Character Density:** Ideographic languages pack more semantic meaning per glyph; shorten horizontal headline boxes or tighten word count by `15–25%` to keep generous whitespace.
4. **Bold Weight Caution:** Certain CJK/Indic typefaces synthesize overly heavy faux-bold; prefer genuine `Medium` / `SemiBold` weights or size contrast over forced bolding.

---

## 5. Locale Formatting Quick Reference

| Region / Locale | Date Order | Thousands / Decimal | Sample Number | Currency Sample | Week Start |
| :--- | :--- | :---: | :---: | :---: | :---: |
| `en-US` | `MM/DD/YYYY` | `,` / `.` | `1,250,400.75` | `$1.25M` | Sunday |
| `en-GB` | `DD/MM/YYYY` | `,` / `.` | `1,250,400.75` | `£1.25M` | Monday |
| `de-DE` | `DD.MM.YYYY` | `.` / `,` | `1.250.400,75` | `1,25 Mio. €` | Monday |
| `fr-FR` | `DD/MM/YYYY` | space / `,` | `1 250 400,75` | `1,25 M€` | Monday |
| `es-ES` / `pt-BR` | `DD/MM/YYYY` | `.` / `,` | `1.250.400,75` | `€1,25M` / `R$1,25M` | Monday / Sunday |
| `ar-SA` / `ar-AE` | `DD/MM/YYYY` (+ optional Hijri) | `,` / `.` (confirm digit style) | `1,250,400.75` | `SAR 1.25M` / `AED 1.25M` | Sunday |
| `he-IL` | `DD/MM/YYYY` | `,` / `.` | `1,250,400.75` | `₪1.25M` | Sunday |
| `zh-CN` / `ja-JP` | `YYYY-MM-DD` / `YYYY/MM/DD` | `,` / `.` | `1,250,400.75` | `¥1.25M` | Monday / Sunday |
| `hi-IN` | `DD/MM/YYYY` | Indian lakh/crore or `,` / `.` | `12,50,400.75` | `₹12.5L` | Monday |

Always confirm ambiguous formats (especially `DD/MM` vs. `MM/DD`, numeral system, Indian vs. international grouping, and fiscal year start month) during the Interactive Discovery Interview.

---

## 6. Microsoft UI Label Policy

- **Always cite the canonical English Ribbon / menu path** inside code spans (e.g., ``Transitions > Morph``, ``Shape Format > Selection Pane``, ``Transform data > Unpivot Columns``).
- **Never guess localized UI labels.** Only show a translated menu name beside the English path when the user confirms the display language of their local Microsoft 365 / Power BI Desktop installation.
- **Keep code, formulas, and identifiers English:** DAX functions, Power Query M steps, Excel worksheet functions (unless localized formula translation is requested), Python variables, and `!!` Morph IDs remain canonical English for portability and debugging.
