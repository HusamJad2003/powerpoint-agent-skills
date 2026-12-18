# Master Layouts, 12-Slot Theme Color Tokens & Typography

> Every PowerPoint path follows official English Microsoft 365 Desktop commands (`Tab > Group > Command`) with its **Expected Visual Result**.

---

## 1. Parent vs. Child Slide Master Hierarchy

- **Click Path:** `View > Slide Master`
- **Fast Shortcut:** Hold **`Shift`** + click the **`Normal View`** icon at the bottom-right status bar.
- **Hierarchy Structure:**
  - **Top Parent Slide (Theme Slide Master):** One large thumbnail at the very top. Controls global fonts, theme colors, repeating logos, background bands, slide numbers, and legal footers across **all** child layouts.
  - **Child Layout Masters:** Indented thumbnails underneath (Title Slide, Section Header, Content + 2 Columns, Title Only, Blank, Custom). Control layout-specific placeholder positions.

### Step-by-Step Corporate Template Setup
1. Select the **top parent thumbnail**.
2. Open `Slide Master > Master Layout` and verify all **5 core placeholders** remain enabled: **Title**, **Text**, **Date**, **Slide Number**, and **Footer**.
   - *Why:* Deleting Date/Footer on the parent master breaks font inheritance and triggers layout conflicts when merging decks.
3. Insert your brand logo, subtle header accent line, or repeating background texture on the parent slide, then right-click → **`Send to Back`**.
4. Insert dynamic slide numbers & disclaimers via `Insert > Slide Number` → check **`Footer`** and **`Slide number`** → `Apply to All`.
5. **Suppress Global Graphics on Cover / Divider Slides:** Select the Title Slide child layout and check:
   `Slide Master > Background > Hide Background Graphics`
   *(Tip: If a master Home button disappears on a specific layout, uncheck this box.)*
6. **Lock Brand Defaults:**
   - Draw a rectangle → apply Accent 1 fill + `Shape Outline > No Outline` → right-click → **`Set as Default Shape`**.
   - Format a text box with your body font, size, and color → right-click → **`Set as Default Text Box`**.
7. **Create Reusable Child Layouts:**
   - Right-click a layout → **`Duplicate Layout`** → **`Rename Layout`** (e.g., `Executive Action + 2 Charts`).
   - Add editable slots via `Slide Master > Insert Placeholder` (`Content`, `Text`, `Picture`, `Chart`, `Table`).
   - **Impact Display Title Formula:** For hero/divider layouts, set title placeholders to `60–96 pt`, `Line Spacing: Multiple 0.8`, and **`Align Text > Bottom`** so multi-line titles expand upward cleanly without colliding with body blocks.
   - Delete unused default layouts so teammates only see approved options.
8. **Exit & Reset:** Click `Slide Master > Close Master View`. On normal slides, apply layouts via `Home > Layout` or repair shifted boxes via `Home > Reset`.

- **Expected Visual Result:** Consistent pixel-locked brand framing, crisp placeholders that accept text/photos in one click, and lightweight file size even in 60-slide decks.

---

## 2. 12-Slot Custom Theme Color Palette (Dynamic Brand Switching)

- **Click Path:** `Design > Variants (dropdown) > Colors > Customize Colors...`
  *(Also available under `Slide Master > Colors > Customize Colors...`)*

| Slot Group | Slots | Recommended Role |
| :--- | :--- | :--- |
| **Base Text / BG** | `Dark 1`, `Light 1`, `Dark 2`, `Light 2` | Keep high-contrast anchor colors (`#0B1220` / `#FFFFFF` or black/white) for instant readability |
| **Primary & Secondary Accents** | `Accent 1` – `Accent 6` | Brand HEX codes (build harmonies using Split Complementary or curated palettes). Put focal call-to-action color in **`Accent 1`** |
| **Interactive Links** | `Hyperlink`, `Followed Hyperlink` | **Copy `Hyperlink` HEX and paste into `Followed Hyperlink`** so clicked menu links keep identical brand color |

- **Critical Inheritance Rule:** Always assign fills, lines, and chart colors from the **Theme Colors** top row. Colors picked via *More Fill Colors* or *Recent Colors* break one-click theme switching.
- **Screen vs. Print:** Use **RGB** HEX values for digital/projector decks; verify contrast against **CMYK** print equivalents for physical handouts.
- **Expected Visual Result:** Editing a single HEX slot recolors shapes, headers, tables, SmartArt, and chart series across every slide simultaneously.

---

## 3. Custom Theme Font Pairings

- **Click Path:** `Slide Master > Fonts > Customize Fonts...`
- Always pick **`+Headings`** and **`+Body`** from the Theme Fonts section at the top of the font dropdown—never hardcode font families on individual slides.

| Context | Headings Font | Body Font | Notes |
| :--- | :--- | :--- | :--- |
| **Modern Windows / Executive** | `Segoe UI` (Bold) | `Segoe UI` (Regular) | Crisp cross-device clarity on Windows & Microsoft 365 |
| **Clean Tech / SaaS** | `Poppins` / `Avenir Next` | `Arial` / `Century Gothic` | Universally clean geometric legibility |
| **Editorial / Strategy** | `Bodoni Bold` / `Rockwell` | `Century Gothic` / `Franklin Gothic Book` | Strong serif-heading vs. clean sans-body contrast |
| **Luxury Display Subtitle** | `Engravers MT` / `TW Cen MT` | `Century Gothic` | Add **`Character Spacing: 20 pt`** or **`Very Loose`** |
| **Global Multi-Script Corporate** | `Dubai` (Bold) | `Dubai` (Regular) | Built into Office 2019/365; balanced glyph metrics |

---

## 4. Template Reuse, Slide Sorter & External Import Hygiene

1. **Structural Cleanup:** Switch to **`View > Slide Sorter`** to view the entire deck at once—delete filler slides and drag sections into clean narrative flow, then return to `View > Normal`.
2. **Replacing Photos in Templates:** Drag images directly onto Picture Placeholders (or click the center icon). Fine-tune framing with `Picture Format > Crop`.
3. **Importing Slides Safely:** When pasting slides copied from an external deck, right-click the thumbnail pane and pick:
   - **`Use Destination Theme`** *(Preferred)*: Automatically maps incoming colors/fonts to your master and prevents duplicate Slide Masters.
   - **`Keep Source Formatting`** *(Avoid unless necessary)*: Spawns an extra Slide Master inside your file, bloating size and polluting color pickers.
4. **Built-In Icon Libraries:** Check template tail slides for cohesive icon packs—recolor imported SVG icons to a single neutral/white tone for instant harmony.
