# Parallax, Split-Crop Title & Infinite Zoom Recipes

Step-by-step builds with exact Z-order stacks, scale factors, and timing math.

---

## 1. 3-Layer Cutout Parallax & Cloud Reveal

### Exact Z-Order Stack (Back → Front)
```text
[Layer 4 — Front]   4 Transparent PNG Clouds (35%–75% opacity, varied scales)
[Layer 3 — Mid-Top] Foreground Cutout PNG (Remove Background > Keep Changes)
[Layer 2 — Mid-Low] Hero Title Text (subtle drop shadow: Blur 12 pt, Transp 45%)
[Layer 1 — Back]    Full Original Landscape Photo (oversized, optional -50% brightness)
```

### Step-by-Step Build
1. Insert a high-res photo with a crisp foreground subject (mountain ridge, skyline, person). Duplicate slide (`Ctrl + D`).
2. Select the foreground copy -> **`Picture Format > Remove Background`** (`تنسيق الصورة > إزالة الخلفية`) -> mark areas to keep/remove -> click **`Keep Changes`** (`الاحتفاظ بالتغييرات`).
3. Copy (`Ctrl + C`) the cutout and paste (`Ctrl + V`) directly over the full original photo (perfect alignment!).
4. Insert your bold headline box, add subtle shadow, and send it **between** Layer 1 and Layer 3 (`Arrange > Send Backward` | `ترتيب > نقل للخلف`).
5. Scatter 4 transparent PNG clouds at corners (`35%–75%` opacity).
6. Duplicate slide (`Ctrl + D`):
   - **Slide A:** Drag all 4 clouds off-canvas along **4 diagonal angles**; drag the Title *down behind* the cutout ridge.
   - **Slide B:** Center-scale (`Ctrl + Shift + Drag`) Layer 1 **`+6%`** (`100% → 106%`, shift up `0.8 cm`), Layer 3 **`+14%`** (`100% → 114%`, shift down `0.4 cm`), lift Title cleanly above the ridge, converge clouds into frame corners.
7. Apply **`Transitions > Morph`** (`1.50 s` punchy reveal, up to `5.00 s` slow cinematic pan).

---

## 2. Vertical Scrolling Parallax (Multi-Section Story)

1. Use an oversized background image (`Picture Format > Corrections: -50` brightness for contrast; Mac crop shortcut `Shift + C`).
2. Group Slide 1 foreground text (`Ctrl + G`). Place Slide 2's grouped text **below** Slide 1's bottom canvas edge (`Ctrl + Scroll Wheel` to zoom out).
3. Duplicate slide (`Ctrl + D`).
4. On Slide 2, move Slide 1's text **above** the top canvas edge, pull Slide 2's text into center view, and shift the background photo up by a **smaller distance (`~40%` of text travel)**.
5. Apply **`Transitions > Morph`** (`1.50–2.00 s`).

> **Workflow Tip:** Finalize all copy *before* building multi-slide parallax so edits don't require updating mirrored off-canvas copies!

---

## 3. Split-Crop Title Reveal Motion Graphics

Broadcast-style intro where headline and subtitle slice cleanly out of a central horizontal divider line.

```text
[Slide 1 — 0.00 s]  Line Flies In (From Left, 1.00 s, Bounce End)  ───────
                    (Title picture cropped down hidden; Subtitle cropped up hidden)
                    Advance Slide: After 00:00.00 (On Mouse Click UNCHECKED)
                                       │
                                       ▼  Morph 1.00 s
[Slide 2 — 2.00 s]           ▲  TITLE UNFOLDS UP  ▲
                         ───────────────────────────────
                             ▼  SUBTITLE UNFOLDS  ▼
```

### Exact Steps
1. Place bold **Title** above and wide-tracked **Subtitle** below.
   *(Wide letter spacing hack: `Format Shape > Text Options > Text Box > Columns = letter count`, press Enter per letter, resize box width.)*
2. Draw a crisp horizontal divider line (`Weight: 3.5–4.5 pt`) between Title and Subtitle.
3. **Copy both text boxes -> Paste as Picture (`لصق كصورة`)** directly in place. **Hide** (don't delete!) original editable text boxes inside `Selection Pane`.
4. **`Picture Format > Crop`:** Align Title picture's **bottom** crop handle precisely on the line; align Subtitle picture's **top** crop handle on the exact same line.
5. Duplicate Slide (`Ctrl + D`):
   - **Slide 1 (Hidden):** Shift-drag Title picture *down* past the line until invisible; Shift-drag Subtitle picture *up* until invisible. Give the line **`Fly In`** (`From Left`, `1.00 s`, `With Previous`, **`Bounce End`** ON). In `Transitions > Advance Slide`, uncheck **`On Mouse Click`** and check **`After: 00:00.00`**.
   - **Slide 2 (Revealed):** Apply **`Transitions > Morph`** (`1.00 s`).
   - **Slide 3 (Optional Reverse Exit):** Duplicate Slide 1, swap line animation to **`Exit > Split (Vertical In, With Previous)`**, and apply `Morph` (`1.00 s`).

---

## 4. Newspaper Zoom & Infinite Zoom Chains

### Newspaper / Document Zoom (Quick Method)
1. Prepare the detailed close-up slide (Slide B).
2. On the overview slide (Slide A), go to **`Insert > Zoom > Slide Zoom`** (`إدراج > تكبير > تكبير شريحة`).
3. Resize the thumbnail to sit cleanly inside your newspaper/tablet/frame area.
4. Remove default border & reflection; add **`Zoom > Zoom Effects > Inner Shadow`** for realistic inset depth.

### Chained Infinite Zoom (`الزووم اللانهائي`)
1. Stack zoomed-out overview (Slide 1) -> mid zoom (Slide 2) -> deep detail (Slide 3).
2. Apply **`Transitions > Morph`** (`1.00–1.50 s`) on Slides 2 and 3.
3. On the intermediate transition slide, uncheck **`On Mouse Click`** under `Transitions > Advance Slide`, check **`After`**, and set **`00:01.00`**.
4. **Audience sees:** A seamless continuous camera dive punching through nested visual worlds without stopping.
