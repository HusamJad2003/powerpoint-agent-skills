# Visual Results Explained (`شرح كيف النتائج`)

Before building an animation, understand **exactly** what the audience sees frame by frame. Every recipe below pairs a **keyframe flow**, **EN + AR Ribbon click path**, **exact numeric parameters**, and a clear **audience-eye description**.

---

## 1. 3D Morph Camera Orbit (`مدار الكاميرا ثلاثي الأبعاد`)

```text
┌───────────────────────────┐                      ┌───────────────────────────┐
│ SLIDE A (Establishing)    │   Morph  1.00–1.50s  │ SLIDE B (Detail Orbit)    │
│   [3D Model] Front-Iso    │ ──────────────────►  │  [3D Model] Y:+45°..+75°  │
│   Scale: 100%  BG: 100%   │   option="byObject"  │  Scale: 135–140% BG:112%  │
│   Callout: Off-right      │                      │  Callout: Glides in       │
└───────────────────────────┘                      └───────────────────────────┘
```

- **EN:** `Insert > 3D Models > Stock 3D Models` -> `Selection Pane (!!model)` -> `Transitions > Morph`
- **AR:** `إدراج > نماذج ثلاثية الأبعاد` ← `جزء التحديد (!!model)` ← `انتقالات > تحويل تدريجي`
- **Parameters:** `Duration: 1.00–1.50 s` | `Y Rotation: +45° to +75°` | `BG Zoom: 108%–115%` | `Z-Order: Bring to Front`
- **What the audience sees:** Camera sweeps smoothly around the solid 3D model as the background gently pushes forward (dolly-zoom feel) and crisp spec text glides in from the edge.
- **ما يراه الجمهور:** تلتف الكاميرا بسلاسة حول المجسم ثلاثي الأبعاد مع تقريب خفيف للخلفية، وتنزلق بطاقة المواصفات من الجانب دون أي قطع مفاجئ.

---

## 2. 3-Layer Parallax Cloud & Cutout Reveal (`إظهار بارالاكس 3 طبقات`)

```text
LAYER STACK (Back → Front)
  1. Full Landscape Photo   : Scale 100%  ──► 106%  (1.0× slow drift)
  2. Title Text (Shadowed)  : Hidden Low  ──► Risen Above Ridge (1.6× speed)
  3. Cutout Foreground PNG  : Scale 100%  ──► 114%  (2.2× fast lens push)
  4. 4 PNG Clouds           : Off-Canvas  ──► Corners (35–75% opacity)
```

- **EN:** `Picture Format > Remove Background > Keep Changes` -> `Arrange > Send Backward` -> `Transitions > Morph`
- **AR:** `تنسيق الصورة > إزالة الخلفية > الاحتفاظ بالتغييرات` ← `ترتيب > نقل للخلف` ← `انتقالات > تحويل تدريجي`
- **Parameters:** `Duration: 1.50–5.00 s` | `Cloud Opacity: 35–75%` | `Title Shadow: Blur 12 pt, Transp 45%`
- **ما يراه الجمهور:** تنقشع السحب نحو الزوايا بينما يرتفع العنوان فعلياً من *خلف* قمة الجبل أو المبنى بعمق سينمائي حقيقي.

---

## 3. Split-Crop Title Reveal (`كشف العنوان بالقصّ المنقسم`)

```text
[0.00 s] Slide 1: Line Flies In (Bounce End)  ───────   (Title & Subtitle cropped hidden)
[1.00 s] Auto-Advance (After: 00:00.00) ──► Morph 1.00 s ──►
[2.00 s] Slide 2:     ▲ TITLE UNFOLDS UP ▲
                 ───────────────────────────
                      ▼ SUBTITLE UNFOLDS ▼
```

- **EN:** `Paste as Picture` -> `Picture Format > Crop` -> `Fly In (With Previous, Bounce End)` -> `Advance After 00:00.00` -> `Morph (1.00 s)`
- **AR:** `لصق كصورة` ← `تنسيق الصورة > اقتصاص` ← `تحرك للداخل (مع السابق، إنهاء بالارتداد)` ← `بعد 00:00.00` ← `تحويل تدريجي`
- **Parameters:** `Line Weight: 3.5–4.5 pt` | `Fly-In: 1.00 s` | `Morph: 1.00 s` | `On Mouse Click: OFF`
- **ما يراه الجمهور:** ينطلق خط أفقي رفيع يتوقف بارتداد ناعم، ثم ينبثق العنوان للأعلى والفرعي للأسفل من قلب الخط.

---

## 4. `!!` Object-Matching Morph (`مطابقة الكائنات المختلفة عبر !!`)

- **EN:** `Home > Select > Selection Pane` (`Alt + F10`) -> rename both `!!badge` -> `Transitions > Morph`
- **AR:** `الشريط الرئيسي > تحديد > جزء التحديد` ← أعد التسمية إلى `!!badge` ← `انتقالات > تحويل تدريجي`
- **Parameters:** `Duration: 0.50–0.80 s` (UI) | `1:1 Unique Name per Slide` | `option="byObject"`
- **ما يراه الجمهور:** يتحول الشكل الأول ولونه وحجمه وموقعه مباشرةً إلى الشكل الثاني في حركة واحدة متصلة بدلاً من التلاشي الباهت.

---

## 5. 3D Flipping Photo Card (`بطاقة صورة ثلاثية الأبعاد قابلة للقلب`)

- **EN:** `Format Shape > Effects > 3-D Rotation (Y = 180°)` -> `Transitions > Morph` on **both** slides
- **AR:** `تنسيق الشكل > تأثيرات > استدارة ثلاثية الأبعاد (Y = 180°)` ← `انتقالات > تحويل تدريجي (الشريحتان)`
- **Parameters:** `Card: 16 cm × 9 cm` | `Depth: 4 pt` | `Scale: 65% ↔ 100%` | `Morph: 2.00 s`
- **ما يراه الجمهور:** تكبر بطاقة الصورة باتجاه الجمهور وتدور 180° حول محورها العمودي لتكشف الوجه الخلفي بالتفاصيل.

---

## 6. 270° Donut Counter & Floating/Bouncy Cards

| Property | 270° Donut Ring | Floating Neumorphic Loop | Bouncy Entrance (Snappy) |
| --- | --- | --- | --- |
| Effect | `Emphasis > Spin` (`270°`) | `Motion Paths > Lines (Down)` | `Motion Paths > Lines (Reversed)` |
| Duration | `1.00 s` | `2.00 s` | `1.20 s` |
| Easing | `Smooth End: 0.75 s` | `Smooth Start/End: 1.00 s` | `Bounce End: 0.35 s` |
| Loop / Auto-rev | Single shot | **`Auto-reverse: ON`**, `Repeat` | Single shot (`Appear` on top) |
| Stagger Delay | KPI Label `+0.40 s` | `0.0 / 0.2 / 0.4 / 0.8 s` | `i × 0.12 s` |

---

## 7. Quick Troubleshooting Table (`حل المشكلات الشائعة`)

| Symptom | Root Cause | Exact Fix |
| --- | --- | --- |
| Slide cross-fades instead of morphing | Missing `!!` prefix or recreated object | Duplicate from Slide A or set `1:1` matching `!!name` |
| 3D model clips mid-Morph | Lower Z-order on one slide | `Bring to Front` on **every** slide |
| Turntable stops when adding Motion Path | Clicked main gallery directly | Use **`Animations > Add Animation`** |
| Floating card snaps abruptly back | `Auto-reverse` unchecked | Enable **`Auto-reverse`** in Effect Options |
| Looping 3-step sequence desyncs | Used `Repeat` on multiple items | Switch to **Audio Bookmark Hack** |
| Bars fly up from bottom slide edge | Missing baseline mask | Add background-colored mask (`No Outline`) |
| Arabic Morph splits cursive letters | Used `Characters` mode | Switch to **`Objects`** or **`Words`** |

## Official Microsoft References

- [Morph transition: Tips and tricks](https://support.microsoft.com/en-us/office/morph-transition-tips-and-tricks-bc7f48ff-f152-4ee8-9081-d3121788024f)
- [Use the Morph transition in PowerPoint](https://support.microsoft.com/office/use-the-morph-transition-in-powerpoint-8dd9c7bada-b74bc-4ff4-95a9-f5bf529f795e)
- [Get creative with 3D models](https://support.microsoft.com/office/get-creative-with-3d-models-b4923a10-f0ae-4ab6-b258-ba5e13d2a45d)
- [3D animation effects in PowerPoint](https://support.microsoft.com/office/3d-animation-effects-in-powerpoint-744319d6-5cfa-4ebf-8461-8d070bdaff96)
