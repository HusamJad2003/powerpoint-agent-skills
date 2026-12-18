# دليل الموشن جرافيكس ثلاثي الأبعاد وشرح كيف النتائج
# Simple 3D Motion Graphics, Morph Choreography & Visual Results Guide (AR + EN)

> دليل عملي مصوّر ثنائي اللغة (عربي / إنجليزي) يشرح خطوة بخطوة كيفية تصميم **موشن جرافيكس ثلاثي الأبعاد بسيط** وانتقالات **Morph** سينمائية داخل Microsoft PowerPoint مباشرةً (بدون Blender أو After Effects) — مع **معاينة بصرية حقيقية** لكل شريحة، ومسارات النقر الدقيقة، والقيم الرقمية، ووصف ما يراه الجمهور فعلياً.

---

## المعاينة الرئيسية: العرض التوضيحي الكامل (14 شريحة / 16:9 HD)

![Hero Cover — Power Skills Hub 24 Agent Skills](../assets/slides/slide_01.png)

- **الملف الجاهز للتحميل والتشغيل:** `templates/Power_Skills_3D_Motion_Showcase.pptx` (يتضمن انتقالات `<p159:morph option="byObject"/>` حقيقية على الشرائح 2–14 وخط `Dubai` عربي RTL سليم).
- **أداة التوليد البرمجي:** [`skills/ppt-3d-showcase-deck-generator/scripts/generate_showcase_deck.py`](../../skills/ppt-3d-showcase-deck-generator/scripts/generate_showcase_deck.py)

---

## 1. منظومة الـ 24 مهارة عبر 6 مجالات متخصصة

![24-Skill Architecture across 6 Domains](../assets/slides/slide_02.png)

المهارات الخمس المخصصة للموشن ثلاثي الأبعاد والتحولات البصرية:

| # | المهارة (`skills/`) | التركيز الأساسي |
| --- | --- | --- |
| 07 | [`ppt-simple-3d-motion-graphics`](../../skills/ppt-simple-3d-motion-graphics/SKILL.md) | نماذج `.glb`/`.fbx`، الحركات الخمس الأصلية، خدع 2D إلى 3D بدون بلندر، بطاقات Flip وNeumorphic |
| 08 | [`ppt-morph-transition-mastery`](../../skills/ppt-morph-transition-mastery/SKILL.md) | قاعدة `!!` في جزء التحديد، أوضاع `byObject`/`byWord`/`byChar`، العجلات الدوارة، حقن OOXML |
| 09 | [`ppt-parallax-and-infinite-zoom`](../../skills/ppt-parallax-and-infinite-zoom/SKILL.md) | بارالاكس 3 طبقات (`Remove Background` + سحب PNG)، كشف العنوان بالقص المنقسم، الزووم اللانهائي |
| 10 | [`ppt-motion-paths-and-looping-animations`](../../skills/ppt-motion-paths-and-looping-animations/SKILL.md) | الارتداد الفيزيائي، معادلات الشلال، عداد الدونات `270°`، خدعة الإشارة الصوتية، تحريك المخططات |
| 11 | [`ppt-3d-showcase-deck-generator`](../../skills/ppt-3d-showcase-deck-generator/SKILL.md) | توليد العرض التنفيذي بـ `python-pptx`، تصدير `1920×1080 PNG`، وشرح كيف النتائج |

---

## 2. خريطة الأزرار السرية في شريط باوربوينت (EN + AR)

![PowerPoint Ribbon & Secret Buttons Map](../assets/slides/slide_03.png)

| الأداة | المسار (EN) | المسار (AR) | لماذا هي أساسية للموشن 3D؟ |
| --- | --- | --- | --- |
| **Selection Pane** | `Home > Select > Selection Pane` (`Alt+F10`) | `الشريط الرئيسي > تحديد > جزء التحديد` | إعادة تسمية الكائنات بـ `!!` لمطابقة أشكال مختلفة في Morph |
| **3D Model Views** | `3D Model Format > 3D Model Views` | `تنسيق النموذج > طرق العرض` | زوايا كاميرا قياسية تمنع اهتزاز المجسم بين الشرائح |
| **Animation Pane** | `Animations > Animation Pane` | `حركات > جزء الحركة` | ضبط التأخير المتتابع (`Delay`) والارتداد (`Bounce End`) والمشغلات |
| **Merge Shapes** | `Shape Format > Merge Shapes` | `تنسيق الشكل > دمج الأشكال` | بناء أقنعة زجاج ضبابي وإطارات غير تقليدية للصور |
| **Crop & Remove Bg** | `Picture Format > Crop / Remove Background` | `تنسيق الصورة > اقتصاص / إزالة الخلفية` | عزل الطبقة الأمامية للبارالاكس والتحكم بمقابض الاقتصاص |

---

## 3. الموشن جرافيكس ثلاثي الأبعاد البسيط (5 حركات أصلية + عمق بدون بلندر)

![Simple 3D Motion Graphics — 5 Native 3D Animations](../assets/slides/slide_04.png)

### الحركات الخمس الأصلية للنماذج ثلاثية الأبعاد (`Animations > 3D` | `حركات > ثلاثي الأبعاد`)

| # | الحركة (EN / AR) | الفئة | الإعداد الموصى به | النتيجة التي يراها الجمهور |
| --- | --- | --- | --- | --- |
| 1 | **Arrive** (`وصول`) | دخول | `1.00–1.50 s`, `With Previous` | يدخل المجسم بسلاسة بدوران خفيف من خارج المنظور |
| 2 | **Turntable** (`قرص دوار`) | توكيد | `Continuous`, `6–12 s`, `Repeat: Until End of Slide` | دوران 360° مستمر كمعرض منتجات احترافي |
| 3 | **Swing** (`أرجحة`) | توكيد | `Small`, `2.0–3.0 s`, `Repeat` | تمايل هادئ يلفت الانتباه دون إزعاج بصري |
| 4 | **Jump & Turn** (`قفز والتفاف`) | توكيد | `1.25–1.75 s`, `On Click` | قفزة حيوية مع لفة كاملة لإبراز نقطة محورية |
| 5 | **Leave** (`مغادرة`) | خروج | `0.75–1.00 s`, `After Previous` | خروج دوراني أنيق لإخلاء المسرح للفكرة التالية |

### وصفة تحويل الأشكال المسطحة 2D إلى 3D بدون بلندر
1. `Format Shape > Effects > 3-D Format` (`تنسيق الشكل > تأثيرات > التنسيق ثلاثي الأبعاد`):
   - **Top Bevel:** `Circle` (`Width: 6 pt`, `Height: 4 pt`)
   - **Depth:** `12 pt` إلى `36 pt` (أغمق بنسبة 15–25% من لون التعبئة)
   - **Material:** `Plastic` أو `Matte` | **Lighting:** `Three Point` (`Angle: 30°–45°`)
2. `3-D Rotation` (`استدارة ثلاثية الأبعاد`): `Isometric Top Up` (`X=35°, Y=325°`).
3. **إرشادات `.glb` الرسمية:** يُنصح بصيغة `.glb` بحجم `< 5–15 MB` وخامات `1024×1024` لضمان عرض سلس بسرعة 60 إطار/ثانية. يمكن تشغيل المشاهد المدمجة داخل المجسم عبر **`Spacebar`** والتنقل بينها بـ **`Ctrl+Tab`**.

---

## 4. شرح كيف النتائج: مدار الكاميرا ثلاثي الأبعاد (`Slide A → Morph → Slide B`)

![3D Morph Camera Orbit Keyframe Breakdown](../assets/slides/slide_05.png)

```text
┌───────────────────────────┐                      ┌───────────────────────────┐
│ SLIDE A (Establishing)    │   Morph  1.00–1.50s  │ SLIDE B (Detail Orbit)    │
│   [3D Model] Front-Iso    │ ──────────────────►  │  [3D Model] Y:+45°..+75°  │
│   Scale: 100%  BG: 100%   │   option="byObject"  │  Scale: 135–140% BG:112%  │
│   Callout: Off-right      │                      │  Callout: Glides in       │
└───────────────────────────┘                      └───────────────────────────┘
```

- **ما يراه الجمهور:** تلتف الكاميرا بسلاسة حول المجسم ثلاثي الأبعاد مع تقريب خفيف للخلفية (`108%–115%` لإحساس Dolly Zoom)، بينما تنزلق بطاقة المواصفات من الجانب الأيمن في نفس اللحظة بدون أي قطع مفاجئ.
- **القاعدة الذهبية:** ضع `Bring to Front` للمجسم في جميع الشرائح، وتجنب تجميع أكثر من مجسم `.glb` ثقيل نشط في نفس انتقال Morph.

---

## 5. بارالاكس 3 طبقات + كشف العنوان بالقصّ المنقسم

![3-Layer Parallax & Split-Crop Title Motion](../assets/slides/slide_06.png)

- **سر البارالاكس الحقيقي:** يجب أن تختلف سرعة وتكبير كل طبقة عن الأخرى (`BG: 1.0×` ← `Title: 1.6×` ← `FG Cutout: 2.2×`). تحريك جميع الطبقات بنفس المسافة يقتل الإحساس بالعمق.
- **ترتيب الطبقات الإلزامي (من الخلف للأمام):** `[Full Photo] → [Title Text] → [Cutout Foreground] → [4 PNG Clouds]`.
- **كشف العنوان بالقص المنقسم:** باوربوينت لا يقتص مربع النص الحي؛ لذلك انسخ النص والصقه كصورة (`Paste as Picture`) مع **إخفاء** النص الأصلي في جزء التحديد للتمكن من تعديله لاحقاً، واضبط `Transitions > Advance Slide > After: 00:00.00` مع إلغاء `On Mouse Click`.

---

## 6. قاعدة `!!` وتوقيت الشلال والارتداد وخدعة الإشارة الصوتية

![Morph !! Rule & Bouncy Waterfall Timing](../assets/slides/slide_07.png)

- **قاعدة `!!` الرسمية:** لمطابقة شكلين أو صورتين مختلفتين تماماً عبر Morph، أعد تسمية العنصر في كلتا الشريحتين بالاسم نفسه مسبوقاً بعلامتي تعجب (مثال: `!!badge`) بمطابقة `1:1` فريدة داخل الشريحة الواحدة.
- **قيود الفيزياء (`Smooth Start / Smooth End / Bounce End`):** مجموع `Smooth start + Smooth end` (أو `Bounce end`) يجب ألا يتجاوز `Duration` الكلي، ولا يُجمع بين `Smooth end` و`Bounce end` على نفس الحركة.
- **خدعة الإشارة الصوتية للتكرار المتزامن:** عند تكرار سلسلة متعددة الخطوات، أدخل ملف صوت صامت طوله `مدة الحركات + فترة التوقف` (مثال: `5.0 s + 2.0 s = 7.0 s`)، فعّل `Loop until Stopped` و`Hide During Show`، أضف إشارة مرجعية عند `00:00.00`، واضبط جميع الحركات على `Trigger > On Bookmark 1`.

---

## 7. الزجاج الضبابي، النيومورفيك، وعدادات الدونات `270°`

![Glassmorphism, Neumorphism & 270° Donut KPI Cards](../assets/slides/slide_08.png)

- **معادلة عداد الدونات:** `Spin Angle = 360° × النسبة` (`75% = 270°`, `85% = 306°`, `50% = 180°`). استخدم `Emphasis > Spin` بمدة `1.00 s` مع `Smooth End: 0.75 s`.
- **البطاقات العائمة (Neumorphic Floating Loop):** `Motion Paths > Lines (Down)`، `Duration: 2.00 s`، `Smooth Start/End: 1.00 s`، مع تفعيل **`Auto-reverse`** وتأخيرات متدرجة (`0.0 / 0.2 / 0.4 / 0.8 s`).

---

## 8. معاينة باقي شرائح العرض التوضيحي (الشرائح 9 – 14)

| الشريحة | الموضوع الرئيسي |
| --- | --- |
| ![Interactive Decks & Sidebar Mockup](../assets/slides/slide_09.png) | **الشريحة 09:** العروض التفاعلية، `Slide Zoom`، المشغلات والقائمة الجانبية القابلة للطي |
| ![AI & python-pptx Automation Pipeline](../assets/slides/slide_10.png) | **الشريحة 10:** خط أتمتة العروض بالذكاء الاصطناعي و`python-pptx` وحقن OOXML Morph |
| ![Power BI Star Schema & DAX](../assets/slides/slide_11.png) | **الشريحة 11:** معمارية Star Schema وأهم أنماط DAX الأساسية |
| ![Power BI Modern UX & AI Visuals](../assets/slides/slide_12.png) | **الشريحة 12:** واجهة Power BI الحديثة وBookmarks وAI Visuals |
| ![Executive Reports & 15-Min Workshops](../assets/slides/slide_13.png) | **الشريحة 13:** التقارير التنفيذية (`7-Step` / `5C`) وسرد البيانات وورشة العمل السريعة (`15 min`) |
| ![Quick-Start & 24-Skill Map](../assets/slides/slide_14.png) | **الشريحة 14:** التثبيت السريع لجميع المهارات الـ 24 عبر PowerShell وBash |

---

## 9. المراجع الرسمية الموثقة

- [Morph transition: Tips and tricks — Microsoft Support](https://support.microsoft.com/en-us/office/morph-transition-tips-and-tricks-bc7f48ff-f152-4ee8-9081-d3121788024f)
- [Use the Morph transition in PowerPoint — Microsoft Support](https://support.microsoft.com/office/use-the-morph-transition-in-powerpoint-8dd9c7bada-b74bc-4ff4-95a9-f5bf529f795e)
- [Get creative with 3D models — Microsoft Support](https://support.microsoft.com/office/get-creative-with-3d-models-b4923a10-f0ae-4ab6-b258-ba5e13d2a45d)
- [3D animation effects in PowerPoint — Microsoft Support](https://support.microsoft.com/office/3d-animation-effects-in-powerpoint-744319d6-5cfa-4ebf-8461-8d070bdaff96)
- تفاصيل المواصفة الرسمية `[MS-PPTX]` لانتقال `CT_MorphTransition` داخل `http://schemas.microsoft.com/office/powerpoint/2015/09/main` موثقة في [`docs/research/microsoft-powerpoint-3d-morph-motion.md`](../research/microsoft-powerpoint-3d-morph-motion.md).
