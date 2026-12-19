# Video-in-Text, Media Playback, Transparent Exports & MP4 Specs

> Exact click paths (official English Microsoft 365 PowerPoint UI), calibrated timings, export presets, and media gotchas.

---

## 1. Video-in-Text Cutout Opener (`Merge Shapes > Subtract`)

Reveals live full-bleed motion video playing strictly inside giant bold letterforms.

### Z-Order Stack (Back → Front)
```text
[Layer 2 — Front]  Solid Cutout Overlay Rectangle (No Outline, e.g. #FFFFFF or #0B1220)
[Layer 1 — Back]   Full-Bleed Looping Video (Insert > Video > This Device, Start: Automatically)
```

### Step-by-Step Build
1. Insert a high-res `16:9` `.mp4` clip (`Insert > Video > This Device`), scale flush edge-to-edge across the slide, open **`Playback`** tab → **`Start: Automatically`**, check **`Loop until Stopped`**.
2. Draw a full-slide solid **Rectangle** covering the entire canvas (`No Outline`, e.g., pure Black `#000000` or White `#FFFFFF`).
3. Insert a **Text Box** with heavy bold display typography (`Impact`, `Montserrat Black`, `Futura Extra Black Condensed`, or `Dubai Bold` for Arabic), sized **`180–260 pt`**, aligned **`Align Center`** + **`Align Middle`**.
4. **Spellcheck NOW** — merging turns text into non-editable vector paths. *(Optional: copy and hide a backup text box in `Selection Pane` first!)*
5. **Exact Selection Order:** Click the **Rectangle FIRST**, hold **`Shift`**, click the **Text Box SECOND** → **`Shape Format > Merge Shapes > Subtract`** (or `Combine`).
6. *(Optional depth)*: Add a subtle `Outer Shadow` (`Blur: 12–18 pt`, `Transp: 55%`) on the cutout mask so the video looks recessed behind the surface.
- **Expected Result:** Crisp live motion video plays continuously through transparent vector letters with zero Photoshop or After Effects.

---

## 2. Cinematic Widescreen Letterbox Video Intro

1. Insert a full-screen background video (`Playback > Start: Automatically`, `Loop until Stopped`, `Mute` if voiceover/music plays separately).
2. Draw **two horizontal black rectangles** (`No Outline`) spanning the full slide width (`~10–12%` of slide height each) positioned just **outside** the top and bottom borders (`Top Bar` above `Y = 0`; `Bottom Bar` below `Y = 19.05 cm`).
3. Animate **Top Bar**: `Animations > Fly In` (`From Top`), **`Duration: 2.00 s`**, **`Delay: 3.00 s`**, **`Start: With Previous`**.
4. Animate **Bottom Bar**: `Animations > Fly In` (`From Bottom`), **`Duration: 2.00 s`**, **`Delay: 3.00 s`**, **`Start: With Previous`** — landing flush inside the top and bottom edges to form classic `2.39:1` cinema letterbox bars.
5. Fade in the main hero title (`Fade`, `1.00 s`, `Delay: 3.50 s`, `With Previous`) centered in the widescreen frame.

---

## 3. Auto-Advancing Intro Video → `Slide Zoom` Hub

Creates a seamless cinema-to-interactive transition without forcing an awkward presenter click when the video ends.

1. **Slide 1 (Intro Video):**
   - `Insert > Video > This Device` → fill `16:9` canvas.
   - `Playback > Trim Video` → cut dead head/tail silence and note the **exact trimmed duration** (e.g., `00:06.40`).
   - `Playback > Start: Automatically`.
   - `Transitions > Advance Slide`: **uncheck `On Mouse Click`**, check **`After:`** and enter exact trimmed duration (`00:06.40`).
2. **Slide 2 (Base Frame / Hub):**
   - Apply a clean `Fade` or `Morph` entry and host your nested **`Slide Zoom`** thumbnails (`No Outline`).
- **Critical Gotcha:** Leaving `On Mouse Click` checked stalls the automatic dive into Slide 2!

---

## 4. Device-Mockup Cropped Video & Background Video Under 3D Models

- **Cropped Video Inside Laptop / Phone Mockup:**
  1. Place the mockup PNG on top (or transparent screen aperture cutout).
  2. Align the video layer behind/inside the screen area and use **`Video Format > Crop`** to trim flush inside the bezel edges.
  3. Set **`Playback > Start: Automatically`** + **`Loop until Stopped`**.
- **Ambient Background Video Behind a 3D Model:**
  1. Insert a looping abstract `.mp4` sent to back (`Ctrl+Shift+[`), `Playback > Start: Automatically`.
  2. Layer a **bottom-scrim rectangle** (`Linear Gradient`, 2 Black stops: `0%` opacity bottom → `100%` transp. middle-top) for headline legibility.
  3. Place the `.glb` 3D model **on top** (`Bring to Front`) — **never** behind a semi-transparent rectangle!
- **Morph Gotcha:** PowerPoint **pauses looping videos briefly while executing a `Morph` transition** and resumes playback after Morph finishes.

---

## 5. Audio Bookmarks, Animated GIF Icons & Off-Screen Story Videos

### Audio Bookmark Sequence Loop (Silent Audio Hack)
1. Prepare or insert a silent `.mp3`/`.wav` clip **slightly longer** than your animation cycle (e.g., **`7.0 s`** clip for a **`5.0 s`** sequence = **`2.0 s` rest pause**).
2. **`Playback`** tab → check **`Loop until Stopped`** + **`Hide During Show`**, set `Start: Automatically`.
3. Move playhead to `00:00.00` (or desired trigger cue) → **`Playback > Add Bookmark`**.
4. Select every animation in the sequence inside `Animation Pane` → **`Timing > Triggers > Start effect on click of:`** → **`On Bookmark 1`**.

### `Lordicon` Animated GIF Circular Menu Icons
1. Open **`Lordicon`**, pick an icon (e.g., Home, Chart, Settings), select animation **`Loop 3D roll`**, tune line thickness, toggle **dark preview**, set icon color to **White** (`#FFFFFF`), and export as **`.gif`**.
2. Insert the `.gif` inside circular menu buttons paired with `Ctrl+K` hyperlinks + `Transitions > Morph`.

### Animated Story Videos (Any PowerPoint Version)
- Build a `Blank` story slide, stage characters **off-canvas** outside the slide borders, and animate entrances strictly via **`Motion Paths`** or **`Fly In`** — **NEVER** apply **`Appear`** to off-screen objects (they become visible off-stage or pop in nowhere!).

---

## 6. Transparent PNG & Logo Conversion Natively Inside PowerPoint

### Recipe A: JPEG Logo → Transparent PNG (No Photoshop)
1. `Insert > Pictures > This Device` → select solid-background `.jpg` logo.
2. Open **`Picture Format > Color > Set Transparent Color`** → click the solid white/colored background *(for complex photo edges, use `Picture Format > Remove Background > Mark Areas to Keep/Remove > Keep Changes`)*.
3. Right-click the cleaned logo → **`Save as Picture...`** → choose **`.png` (`Portable Network Graphics`)**!

### Recipe B: Flatten Grouped Vector Cards to Transparent PNG
1. Group layered shapes/icons/callouts (**`Ctrl+G`**).
2. Right-click the group border → **`Save as Picture...`** → strictly **`.png`** *(saving as `.jpg` destroys transparency and adds a solid white box!)*.
3. Delete complex stacked shapes if desired and re-insert the crisp PNG for snappy Slide Show performance and effortless `Selection Pane` toggling.

### Recipe C: Live Drag-Transparency Photo Compositing
- When overlaying a foreground photo over a `16:9` background photo inside PowerPoint, PowerPoint automatically renders the dragged object **semi-transparent mid-drag** — use that live ghost view to align horizon lines, road vanishing points, or perspective edges accurately without external editors!

---

## 7. Export, Security & Slide Size Specifications

| Deliverable / Task | Exact Path & Settings |
| :--- | :--- |
| **Standard 16:9 Canvas** | `33.87 cm × 19.05 cm` (`13.333" × 7.5"`, 720p base, scales cleanly to 1080p/4K) |
| **Full HD Design Canvas** | **`67.73 cm × 38.10 cm`** (`Design > Slide Size > Custom`) — crisp hairline UI & gauge precision |
| **3D Laptop Screen Asset** | Set canvas to **`2560 × 1600 px`**, crop photo `16:9`, **`Save As > PNG > Just This One`** |
| **Vertical Social Video** | `9:16` (`19.05 cm × 33.87 cm` or `1080 × 1920` equiv. ratio) |
| **Resize `16:9` → `A4` Print** | `Design > Slide Size > Custom` → **`Ensure Fit`** *(NEVER `Maximize` — clips content!)* |
| **Export MP4 Video** | **`File > Export > Create a Video`** → pick `Full HD (1080p)` or `Ultra HD (4K)`, choose `Use Recorded Timings and Narrations` (or set default seconds per slide) → `Create Video` |
| **PowerPoint Show (Locked Playback)** | **`File > Save As > PowerPoint Show (.ppsx)`** — opens directly in Slide Show mode |
| **Password Encryption** | **`File > Info > Protect Presentation > Encrypt with Password`** |
| **Compress Media (Email `< 25 MB`)** | **`File > Info > Compress Media`** (`Standard 720p` / `Full HD 1080p`) + **`Picture Format > Compress Pictures`** |
| **Browser Quick-Launch** | Open **`PowerPoint.new`** for instant cloud editing when desktop app is unavailable |
