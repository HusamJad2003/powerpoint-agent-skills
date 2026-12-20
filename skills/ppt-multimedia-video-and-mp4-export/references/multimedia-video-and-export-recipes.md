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

---

<!-- ARCHIVED_FULL_SKILL_DETAILS_V7 -->
## Quick Reference Appendix (Archived Verbatim from `SKILL.md`)

# PowerPoint Multimedia, Video-in-Text & MP4 Export

Turn Microsoft PowerPoint into a **lightweight motion-video, logo-prep, and broadcast-intro studio** — keeping media loops crisp, file sizes lean, and exports artifact-free.

---

## When to Use This Skill
- Creating **Video-in-Text** cutout openers (`Merge Shapes > Subtract` over auto-playing video).
- Building **cinematic widescreen letterbox video intros** or **auto-advancing intro videos** flowing into `Slide Zoom`.
- Trimming video/audio clips (`Playback > Trim Video`), configuring **Audio Bookmarks**, or looping background videos under 3D models.
- Embedding **cropped videos inside laptop/phone mockups** or **animated `Lordicon` GIF** icons.
- Exporting decks cleanly to **`.mp4` video** (1080p/4K), **`.ppsx` PowerPoint Show**, or **password-protected `.pptx`**.
- Converting **JPEG logos to transparent PNGs** or **saving grouped vector cards as transparent PNGs** natively inside PowerPoint.

---

## Progressive Disclosure Reference
- [Video-in-Text, Media Playback, Transparent Exports & MP4 Specs](./multimedia-video-and-export-recipes.md) — Exact click paths, letterbox timing, `Video-in-Text` selection order, `67.73 × 38.10 cm` Full HD canvas, `Ensure Fit` vs `Maximize`, `2560 × 1600 px` 3D screen PNG export, and audio-bookmark loop hygiene.

---

## Quick Multimedia & Export Decision Table
| Need | Exact PowerPoint Path / Setting | Critical Gotcha |
| :--- | :--- | :--- |
| **Video-in-Text Cutout** | Rect + Bold Text → `Merge Shapes > Subtract` over auto-playing video | **Rect FIRST, text SECOND**; spellcheck first |
| **Letterbox Video Intro** | Full video + Top/Bottom black bars: `Fly In`, **`2.0 s` dur**, **`3.0 s` delay**, `With Previous` | Match bar edges flush to `16:9` borders |
| **Intro Video → `Slide Zoom`** | `Playback > Start: Automatically` + `Transitions > After: [video length]` | **Uncheck `On Mouse Click`**! |
| **Video Inside Mockup Frame** | Align video over laptop/phone screen → `Video Format > Crop` | Keep aspect ratio locked; avoid stretching |
| **Trim Video / Audio** | `Playback > Trim Video` / `Trim Audio` | Trim excess silence **before** matching `After` transition |
| **Multi-Step Sequence Loop** | Silent audio slightly longer than sequence + `Add Bookmark` + `Trigger > On Bookmark 1` | Check `Loop until Stopped` + `Hide During Show` |
| **Animated Icon Menu** | `Lordicon` (`Loop 3D roll`, white on dark preview) → export `.gif` | Verify transparent/dark-matched BG inside circles |
| **JPEG Logo → Transparent PNG** | `Picture Format > Color > Set Transparent Color` → right-click `Save as Picture` **`.png`** | Never save as `.jpg` (re-adds white BG) |
| **Group → Transparent PNG** | `Ctrl+G` → right-click → `Save as Picture` (**PNG**!) | Flattens complex cards for fast Morph/triggers |
| **Export MP4 Video** | `File > Export > Create a Video` (`1080p` / `4K`, `Use Recorded Timings and Narrations`) | Set **exact slide wait seconds** for static slides |
| **Read-Only Kiosk Show** | `File > Save As > PowerPoint Show (.ppsx)` + `Encrypt with Password` (optional) | Keep editable master `.pptx` separately! |
| **Resize `16:9` → `A4` Print** | `Design > Slide Size > Custom` → choose **`Ensure Fit`** | **Never `Maximize`** (clips text off edges!) |

---

## ALWAYS DO / NEVER DO

### ALWAYS DO
- **ALWAYS** embed local video/audio assets (`Insert > Video > This Device`) or verify codec compatibility (`H.264 .mp4` + `AAC` audio) before sharing offline.
- **ALWAYS** uncheck **`Transitions > Advance Slide > On Mouse Click`** and set **`After`** to exact trimmed clip duration on auto-advancing video intro slides.
- **ALWAYS** use **`Motion Paths`** or **`Fly In`** — never **`Appear`** — for animated story characters staged off-canvas.
- **ALWAYS** save cutout logos and grouped transparent callout cards as **`.png`** via `Right-click > Save as Picture`.
- **ALWAYS** pick **`Ensure Fit`** when resizing a Widescreen `16:9` deck down to `A4` or `4:3`.

### NEVER DO
- **NEVER** select the text box *before* the rectangle when creating a **Video-in-Text** cutout (`Merge Shapes > Subtract`).
- **NEVER** save a transparent logo or grouped shape as **`.jpg`** (strips alpha transparency immediately).
- **NEVER** pick **`Maximize`** when shrinking Widescreen slides to `A4` (slices off titles and margins).
- **NEVER** assume a looping background video keeps playing smoothly *during* a `Morph` transition (PowerPoint pauses video playback mid-Morph).
- **NEVER** overwrite your editable `.pptx` master with `.ppsx` or a compressed `.mp4`-only export.

---

## Protocol & Verification Gate

Follow [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) for multilingual execution, 2-round intake (Fast-Track skip + Pre-Build Brief), and Anti-AI-Slop rules.

- **Intake focus:** Confirm (1) goal (Video-in-Text, intro/outro, narrated MP4, kiosk loop, story video, transparent PNG logo), (2) source clips/audio/`Lordicon` GIFs, (3) `Automatically` + `Hide`/loop/`Mute`/auto-advance into Zoom, (4) size (`16:9` `33.87×19.05 cm`, Full HD `67.73×38.10 cm`, `9:16`, `.ppsx`, encrypted `.pptx`, `1080p/4K .mp4`), (5) language/captions `.vtt`/bold font (`Impact`, `Montserrat Black`, `Dubai Bold`), (6) email `< 25 MB` compression vs. kiosk/Teams.
- **Script cutouts & accessibility:** Spellcheck and verify RTL cursive ligature continuity *before* `Merge Shapes > Subtract`; attach `.vtt` captions (`Playback > Insert Captions`) and Alt Text.
- **Verify:** Full `F5` playback/auto-advance, account for Morph briefly pausing looping videos, transparent logos strictly `.png` (zero white box), synced `.mp4` audio/video, and `File > Info > Compress Media`/`Compress Pictures` (back up masters first). Pair with [`ppt-merge-shapes-and-image-masking`](../../ppt-merge-shapes-and-image-masking/SKILL.md), [`ppt-creative-typography-and-kinetic-text`](../../ppt-creative-typography-and-kinetic-text/SKILL.md), or [`ppt-parallax-and-infinite-zoom`](../../ppt-parallax-and-infinite-zoom/SKILL.md).
