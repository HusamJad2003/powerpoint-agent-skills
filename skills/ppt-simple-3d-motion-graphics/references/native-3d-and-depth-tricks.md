# Native 3D Animations, Depth Tricks & 3D Card Recipes

Detailed step-by-step playbook for **Simple 3D Motion Graphics (`3D موشن جرافيكس البسيط`)** inside Microsoft PowerPoint.

---

## 1. 3D Model Format Controls & `.glb` Asset Standards

- **EN Path:** `Insert > 3D Models > Stock 3D Models` | `This Device...`
- **AR Path:** `إدراج > نماذج ثلاثية الأبعاد > نماذج من المخزون` | `هذا الجهاز...`
- **Contextual Tab:** `3D Model Format` (`تنسيق النموذج ثلاثي الأبعاد`)
  - **3D Model Views (`طرق عرض النموذج ثلاثي الأبعاد`):** Instant orthographic/perspective camera presets.
  - **Pan & Zoom (`التحريك والتكبير`):** Crops and zooms the camera inside the object bounding box.
  - **Reset 3D Model (`إعادة تعيين النموذج ثلاثي الأبعاد`):** Restores default orientation and scale.
  - **Scenes (`مشاهد`):** Animated 3D models (running-person badge) carry up to **~18 embedded animation clips**. Play/Pause with **`Spacebar`** and switch scenes via **`Ctrl + Tab`** or the `Scenes` menu.

| Criterion | Recommended Spec | Why |
| --- | --- | --- |
| Preferred format | **`.glb`** (Binary glTF 2.0) | Self-contained geometry, PBR textures, and clips in one compact file |
| `.fbx` caution | Convert to `.glb` when possible | Office security policies may restrict embedded `.fbx` playback |
| Static formats | `.obj`, `.3mf`, `.stl`, `.ply` | Supported for static meshes (`.stl` / `.ply` lack textures/color) |
| Target file size | **`< 5–15 MB`** per model | Prevents PPTX bloat and keeps Morph at smooth 60 FPS |
| Texture size | `1024×1024` or `512×512` (Low-Poly / Decimated) | Ensures crisp rendering on standard laptops |

---

## 2. All 5 Native 3D Animations — Effect Options Matrix

Select a 3D model -> **`Animations > 3D`** (`حركات > ثلاثي الأبعاد`) -> **`Effect Options`** (`خيارات التأثير`):

| Animation (EN / AR) | Axis & Direction Options | Amount / Intensity | Typical Duration | Audience-Eye Result (`شرح كيف النتائج`) |
| --- | --- | --- | --- | --- |
| **Arrive** (`وصول`) | `In Place`, `Up`, `Down`, `Left`, `Right`; X/Y/Z axis | Subtle / Strong | `1.00–1.50 s` | The 3D model glides cleanly into perspective from off-angle with soft rotational settling. |
| **Turntable** (`قرص دوار`) | Y (vertical spin), X (tilt), Z (roll); CW / CCW; Object vs Scene Center | `Half Spin`, `Full Spin`, **`Continuous`** | `6.00–12.00 s` | Smooth 360° luxury showroom display; pair with `Repeat: Until End of Slide`. |
| **Swing** (`أرجحة`) | Left-Right, Back-Forth, Jump & Swing | **`Small`** (`خفيف`) / `Strong` (`قوي`) | `2.00–3.00 s` | Gentle pendulum motion drawing attention to a hero globe or icon without dizzying rotation. |
| **Jump & Turn** (`قفز والتفاف`) | Rotation direction; Jump height | `Small` / `Strong` | `1.25–1.75 s` | Playful energetic hop + full mid-air spin — ideal for interactive highlights and milestones. |
| **Leave** (`مغادرة`) | `In Place`, `Up`, `Down`, `Left`, `Right` | Subtle / Strong | `0.75–1.00 s` | Clean rotational exit clearing the stage smoothly for the next idea. |

### Pro Combo: Off-Canvas Glide + Continuous Turntable
1. Apply **`Animations > Turntable`** -> **`Effect Options > Continuous`**, **`Timing > Repeat: Until End of Slide`**, `Duration: 8.00 s`.
2. Click **`Animations > Add Animation > Motion Paths > Lines`** (`إضافة حركة > مسارات الحركة > خطوط`) — never use the main gallery!
3. Drag the path origin off-canvas, set `Start: With Previous`, `Duration: 1.50 s`, `Smooth End: 0.90 s`.
4. **Result:** The product enters smoothly while already turning under studio lighting.

---

## 3. 2D-to-3D Depth, Bevel, Lighting & Perspective (Zero Blender)

- **EN:** `Right-click > Format Shape > Effects > 3-D Format` & `3-D Rotation`
- **AR:** `نقر يمين > تنسيق الشكل > تأثيرات > التنسيق ثلاثي الأبعاد` و `استدارة ثلاثية الأبعاد`

| Effect | Parameter | Recommended Value | Visual Effect |
| --- | --- | --- | --- |
| **Top Bevel** (`شطف علوي`) | Preset / Size | `Circle` or `Relaxed Inset` — `W: 6 pt, H: 4 pt` | Soft specular edge catching light like machined aluminum or glass |
| **Bottom Bevel** (`شطف سفلي`) | Preset / Size | `Circle` — `W: 4 pt, H: 2 pt` | Grounded back-edge finish |
| **Depth** (`العمق`) | Height & Color | `12–36 pt` (15–25% darker than base fill) | Solid extruded slab thickness |
| **Contour** (`محيط خارجي`) | Width & Color | `0 pt` clean / `1 pt` bright cyan/gold | Optional luminous sci-fi edge highlight |
| **Material** (`مادة`) | Surface | `Matte`, `Warm Matte`, `Plastic`, or `Metal` | Controls highlight sheen |
| **Lighting** (`إضاءة`) | Rig & Angle | `Three Point` or `Balanced`, `Angle: 30°–45°` | Studio key + rim + fill light |
| **3-D Rotation** | Preset | `Isometric Top Up` (`X=35°, Y=325°, Z=0°`) | Crisp floating dashboard/card stack |

### Isometric Platform Stack (3 Layers)
1. Stack 3 rounded rectangles (`Layer 1 Base`, `Layer 2 Mid`, `Layer 3 Hero`).
2. Apply identical `Isometric Top Up` rotation + `Depth: 10–14 pt`.
3. Offset Y upward by `1.1–1.3 cm` per layer.
4. Add ambient shadow (`Transparency: 65%`, `Blur: 24 pt`, `Distance: 18 pt`).

### 3D Folded Infographic Ribbon
- Vertical rectangle (`No Outline`) + two right triangles at top/bottom corners (`50%` transparency, one flipped via `Rotate > Flip Horizontal`) + darker gradient backing rectangle behind the fold.

---

## 4. 3D Flipping Photo Cards with Morph

1. Dark canvas (`#0B1220`). Insert a **Rounded Rectangle** (`16 cm × 9 cm`, `No Outline`).
2. Fill front face with a photo (`Format Shape > Fill > Picture or texture fill`).
3. Create back face (title + KPI stats) with `3-D Format > Depth: 4 pt`. Name with `!!` in Selection Pane (`!!card_front`, `!!card_back`).
4. Duplicate slide (`Ctrl + D`).
   - **Slide A:** Scale `65%`, `3-D Rotation: X=0°, Y=0°, Z=0°` (Photo Front).
   - **Slide B:** Scale `100%`, `3-D Rotation: X=0°, Y=180°, Z=0°` (Stats Back — mirror content so text reads left-to-right/right-to-left cleanly).
5. Apply **`Transitions > Morph`** (`2.00 s`) to **both** slides so forward & backward navigation flip smoothly.

---

## 5. Floating Instagram & Neumorphic 3D Cards

### Floating Neumorphic Card Loop
- Group card elements (`Ctrl + G`). Apply `Motion Paths > Lines (Down)` (`~0.4–0.6 cm` travel).
- Set `Start: With Previous`, `Duration: 2.00 s`, `Smooth Start: 1.00 s`, `Smooth End: 1.00 s`, **`Auto-reverse: Checked`**, `Repeat: Until End of Slide`.
- Double-click **Animation Painter** (`ناسخ الحركة`) to copy onto remaining cards, staggering delays (`0.0 / 0.2 / 0.4 / 0.8 s`).

### Floating Instagram / Social Card Carousel
- Fan 3 rounded `4:5` photo cards horizontally: Left (`Y=+18°, Scale 85%`), Center (`Y=0°, Scale 112%`), Right (`Y=-18°, Scale 85%`).
- Add `1 pt` white inner border (`75%` transparency) + soft shadow (`Transp 55%, Blur 28 pt, Dist 20 pt`).
- Duplicate slide, shift carousel left by 1 card, apply `Transitions > Morph` (`0.85 s`).

---

## 6. 3D Glowing Charts & Staircase Pie Infographics

### 3D Staircase Pie / Donut Infographic
1. Insert a **Doughnut/Pie Chart** (`Insert > Chart > Doughnut`) with 5–7 equal values; remove title/legend.
2. Cut (`Ctrl + X`) -> **`Paste Special > Picture (Enhanced Metafile / Graphic)`** -> **Ungroup twice** (`Ctrl + Shift + G`).
3. Remove all outlines (`No Outline`). Apply `3-D Rotation > Isometric Top Up` + `Depth: 18–28 pt`.
4. Offset slices vertically into a subtle staircase (`Bring Forward` / `Send Backward`). Add white rotated icons + callout arrows.

### 3D Glowing Accent Bars
- Vertical rounded bars on `#0B1220` filled with 2-stop gradient (e.g., `#38BDF8` -> `#0284C7` or `#F59E0B` -> `#B45309`).
- Apply `Format Shape > Effects > Glow`: matching accent color, `Size: 12–18 pt`, `Transparency: 55–65%`, `Top Bevel: Circle (3 pt)`, and faint tight reflection (`Transparency: 75%`).

---

## 7. 3D Camera Orbit Morph & Circular Text Equator

```mermaid
flowchart LR
  A["Slide A: Scale 100%, Y=0°, X=10°<br/>BG: Zoom 100%"] -->|"Transitions > Morph<br/>1.00 s | byObject"| B["Slide B: Scale 135%, Y=+45°, X=22°<br/>BG: Zoom 112% + Shift Left"]
  B -->|"Transitions > Morph<br/>0.90 s | byObject"| C["Slide C: Scale 65% (Left), Y=-30°<br/>KPI Card Enters from Right"]
```

- **Buffer Slide Reset Trick:** Insert an invisible duplicate slide with `Transitions > None` (`After: 00:00.00`) whenever you need to reset a 3D model's angle without an awkward cross-screen spin.
- **Circular Text Around a 3D Globe:** `Shape Format > Text Effects > Transform > Circle`, match `Width = Height` (e.g., `12×12 cm`), expand **Character Spacing** with ` --- ` separators, and rotate slightly across Morph slides.
