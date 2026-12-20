---
name: ppt-multimedia-video-and-mp4-export
description: >-
  Multimedia PowerPoint and exports: Video-in-Text cutouts, widescreen intros,
  device-mockup video loops, Trim, Audio Bookmarks, Lordicon GIFs, transparent PNG
  logos, Create a Video MP4, PPSX, password, A4.
---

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
- [Video-in-Text, Media Playback, Transparent Exports & MP4 Specs](./references/multimedia-video-and-export-recipes.md) — Exact click paths, letterbox timing, `Video-in-Text` selection order, `67.73 × 38.10 cm` Full HD canvas, `Ensure Fit` vs `Maximize`, `2560 × 1600 px` 3D screen PNG export, and audio-bookmark loop hygiene.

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

Follow [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) for multilingual execution, 2-round intake (Fast-Track skip + Pre-Build Brief), and Anti-AI-Slop rules.

- **Intake focus:** Confirm (1) goal (Video-in-Text, intro/outro, narrated MP4, kiosk loop, story video, transparent PNG logo), (2) source clips/audio/`Lordicon` GIFs, (3) `Automatically` + `Hide`/loop/`Mute`/auto-advance into Zoom, (4) size (`16:9` `33.87×19.05 cm`, Full HD `67.73×38.10 cm`, `9:16`, `.ppsx`, encrypted `.pptx`, `1080p/4K .mp4`), (5) language/captions `.vtt`/bold font (`Impact`, `Montserrat Black`, `Dubai Bold`), (6) email `< 25 MB` compression vs. kiosk/Teams.
- **Script cutouts & accessibility:** Spellcheck and verify RTL cursive ligature continuity *before* `Merge Shapes > Subtract`; attach `.vtt` captions (`Playback > Insert Captions`) and Alt Text.
- **Verify:** Full `F5` playback/auto-advance, account for Morph briefly pausing looping videos, transparent logos strictly `.png` (zero white box), synced `.mp4` audio/video, and `File > Info > Compress Media`/`Compress Pictures` (back up masters first). Pair with [`ppt-merge-shapes-and-image-masking`](../ppt-merge-shapes-and-image-masking/SKILL.md), [`ppt-creative-typography-and-kinetic-text`](../ppt-creative-typography-and-kinetic-text/SKILL.md), or [`ppt-parallax-and-infinite-zoom`](../ppt-parallax-and-infinite-zoom/SKILL.md).
