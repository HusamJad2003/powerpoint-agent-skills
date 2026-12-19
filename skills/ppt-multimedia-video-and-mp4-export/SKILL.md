---
name: ppt-multimedia-video-and-mp4-export
description: >-
  Builds cinematic multimedia PowerPoint decks and exports clean MP4 videos,
  PPSX shows, transparent PNGs, and GIF assets: Video-in-Text cutouts,
  letterbox widescreen video intros, auto-advancing intro videos into Slide
  Zoom, cropped device-mockup video loops, Video Trim, Audio Bookmarks,
  Lordicon animated GIF menus, JPEG-to-PNG transparent logos inside PowerPoint,
  off-screen animated story videos, File > Export > Create a Video (.mp4),
  password encryption, and Full HD / A4 Slide Size export hygiene. Use when
  embedding video/audio, building Video-in-Text intros, exporting MP4/PPSX, or
  converting logos/groups to transparent PNGs inside PowerPoint.
---

# PowerPoint Multimedia, Video-in-Text & MP4 Export

Turn Microsoft PowerPoint into a **lightweight motion-video, logo-prep, and broadcast-intro studio** — keeping media loops crisp, file sizes lean, and exports artifact-free.

## When to Use This Skill
- Creating **Video-in-Text** cutout openers (`Merge Shapes > Subtract` over auto-playing video).
- Building **cinematic widescreen letterbox video intros** or **auto-advancing intro videos** flowing into `Slide Zoom`.
- Trimming video/audio clips (`Playback > Trim Video`), configuring **Audio Bookmarks**, or looping background videos under 3D models.
- Embedding **cropped videos inside laptop/phone mockups** or **animated `Lordicon` GIF** icons.
- Exporting decks cleanly to **`.mp4` video** (1080p/4K), **`.ppsx` PowerPoint Show**, or **password-protected `.pptx`**.
- Converting **JPEG logos to transparent PNGs** or **saving grouped vector cards as transparent PNGs** natively inside PowerPoint.

## Progressive Disclosure Reference
- [Video-in-Text, Media Playback, Transparent Exports & MP4 Specs](./references/multimedia-video-and-export-recipes.md) — Exact click paths, letterbox timing, `Video-in-Text` selection order, `67.73 × 38.10 cm` Full HD canvas, `Ensure Fit` vs `Maximize`, `2560 × 1600 px` 3D screen PNG export, and audio-bookmark loop hygiene.

## Universal Language & Script Execution
- **Mirrors User Language:** Conduct intake, subtitles, voiceover scripts, and captions in any language (LTR, RTL, CJK, Indic, BiDi).
- **Video-in-Text Cutouts:** Spellcheck thoroughly **before** `Merge Shapes > Subtract`! Works beautifully for **Arabic/Hebrew RTL** bold display scripts too — verify ligature continuity *before* converting text to vector cutout geometry.
- **Captions & Accessibility:** Add closed captions/subtitles (`Playback > Insert Captions` `.vtt` file) and descriptive Alt Text for muted autoplay or screen-reader compliance.
- **Canonical UI Paths:** Always cite English Ribbon anchors (`Playback > Trim Video`, `File > Export > Create a Video`) with optional localized labels when asked.

## Mandatory Interactive Discovery Interview (Ask Before Building)
Before building a multimedia deck, Video-in-Text intro, or MP4 export workflow, ask these **5–6 concise questions** in the user's language:
1. **Media deliverable goal:** Video-in-Text opener, cinematic intro/outro, narrated training MP4, looping kiosk video, animated story video, or transparent PNG/logo asset export? *(Default: 16:9 widescreen intro + clean 1080p MP4 export)*
2. **Source media ready?** Local `.mp4` stock clips, voiceover/music tracks, animated GIFs (`Lordicon`), or logos/grouped graphics needing transparent PNG conversion? *(Default: specify stock clip dimensions + `16:9` crop specs)*
3. **Playback & loop behavior:** Autoplay on slide load (`Automatically`), click-to-play, continuous loop (`Loop until Stopped`), `Mute`/`Fade`, or auto-advance into a `Slide Zoom` hub? *(Default: `Automatically` + `Hide` controls, smooth transition out)*
4. **Canvas & export target:** Standard `16:9` (`33.87 × 19.05 cm`), **Full HD `67.73 × 38.10 cm`**, vertical `9:16` social reel, `.ppsx` show, encrypted `.pptx`, or `1080p / 4K .mp4`? *(Default: `16:9` widescreen → `1080p MP4` or `.pptx`)*
5. **Language, captions & typography:** Output language, script direction, bold display font for cutouts (`Impact`, `Montserrat Black`, `Dubai Bold`), and caption/`.vtt` requirement? *(Default: match prompt language + thick geometric display font)*
6. **File-size & distribution constraints:** Email attachment (`< 25 MB` — compress media!), offline USB/kiosk, or Teams/Zoom screen share? *(Default: `File > Info > Compress Media` → Full HD/HD balance)*

- **Fast-Track Rule:** On **`"use recommended defaults"`**, echo choices in 4 lines and proceed directly.
- **Pre-Build Confirmation Brief:** Summarize media layer stack, playback triggers, slide timing (`After` auto-advance), export resolution/format, and file-size check before building.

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

## Craft & Verification Gate
- **Anti-AI-Slop Standard:** Ban jarring unmuted autoplay blast music, un-trimmed dead video intros, low-resolution pixelated stock clips, `.jpg` white-box logos pasted onto colored slides, and `Appear` animations on off-screen story characters.
- **Post-Build Verification Checklist:**
  1. Test **full Slide Show (`F5`)** end-to-end: confirm every video starts automatically, loops cleanly, and advances on exact trimmed duration.
  2. Note **Morph limitation:** looping videos **pause briefly during a Morph transition** and resume once Morph finishes — plan dramatic video reveals on static cuts or after Morph settles.
  3. Confirm transparent logos/cards were exported strictly as **`.png`** (zero white bounding box).
  4. Verify exported **`.mp4`** plays audio/video in sync with zero clipped edges or skipped slides.
  5. Run **`File > Info > Compress Media`** / **`Compress Pictures`** when sharing via email while keeping masters backed up.
- **Multi-Skill Handoff:** Pair with cutouts in [`ppt-merge-shapes-and-image-masking`](../ppt-merge-shapes-and-image-masking/SKILL.md), kinetic titles in [`ppt-creative-typography-and-kinetic-text`](../ppt-creative-typography-and-kinetic-text/SKILL.md), or Infinite Zoom chains in [`ppt-parallax-and-infinite-zoom`](../ppt-parallax-and-infinite-zoom/SKILL.md).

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
