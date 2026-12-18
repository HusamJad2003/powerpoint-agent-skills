# مرجع الموشن جرافيكس ثلاثي الأبعاد والانتقال التدريجي (Morph) في PowerPoint
# Microsoft PowerPoint 3D Motion Graphics, Morph & Choreography Reference (EN + AR)

> **نوع المستند / Document Type:** مرجع تقني موثّق (عربي + إنجليزي) | Official 3D & Morph Technical Reference  
> **النطاق / Scope:** Microsoft 365 PowerPoint — جميع الحركات ثلاثية الأبعاد الخمس الأصلية، خيارات التأثير، تدوير الكاميرا عبر Morph، قاعدة `!!` للمطابقة، مسارات الحركة والـ Easing، المشغّلات، معادلات الشلال الزمني، وإرشادات ملفات `.glb/.fbx`.

---

## 1. الحركات ثلاثية الأبعاد الخمس الأصلية / The 5 Native 3D Animations

تظهر هذه الحركات تلقائياً في تبويب **`Animations > 3D`** (`حركات > ثلاثي الأبعاد`) عند تحديد أي نموذج ثلاثي الأبعاد مُدرَج (`.glb`, `.glTF`, `.fbx`, `.obj`):

| # | الحركة (EN) | الحركة (AR) | الفئة / Category | السلوك البصري / Visual Behavior | الاستخدام المثالي / Best Use Case |
|---|---|---|---|---|---|
| 1 | **Arrive** | **وصول** | Entrance (دخول) | يدخل النموذج إلى المشهد بدوران ثلاثي الأبعاد سلس من خارج المنظور أو بتدريج زاوي | كشف المنتج أو الشخصية في أول شريحة افتتاحية |
| 2 | **Turntable** | **قرص دوار** | Emphasis (توكيد) | يدور النموذج حول محوره (أو باستمرار `Continuous`) لعرض جميع جوانبه 360° | عرض منتجات، أجهزة، مجسمات معمارية، أو شعارات ثلاثية الأبعاد |
| 3 | **Swing** | **أرجحة** | Emphasis (توكيد) | يتأرجح النموذج يميناً ويساراً (أو للأمام والخلف) مثل البندول حول محوره | جذب انتباه بصري هادئ لشخصيات، كرات أرضية، أو أيقونات حية |
| 4 | **Jump & Turn** | **قفز والتفاف** | Emphasis (توكيد) | يقفز النموذج للأعلى ويدور في الهواء دورة كاملة ثم يهبط بمكانه | لحظات الاحتفال، إبراز نقطة محورية، أو تفاعل الألعاب التعليمية |
| 5 | **Leave** | **مغادرة** | Exit (خروج) | يدور النموذج ويختفي تدريجياً من المنظور ثلاثي الأبعاد | إخلاء المسرح لعنصر جديد دون قطع مفاجئ |

---

## 2. خيارات التأثير ثلاثية الأبعاد / 3D Animation Effect Options

بعد تطبيق أي حركة ثلاثية الأبعاد، اضغط **`Animations > Effect Options` | `حركات > خيارات التأثير`** لضبط:

- **Direction / Axis | الاتجاه والمحور:**
  - دوران حول المحور **Y (عمودي — أفقي الدوران)** للاستعراض الدوار `Turntable`.
  - دوران حول المحور **X (أفقي — إمالة أمامية/خلفية)** لإظهار السقف/القاعدة.
  - دوران حول المحور **Z (العمق)** للتأرجح الدائري.
  - خيارات **In Place / Up / Down / Left / Right** في `Arrive` و`Leave` و`Jump & Turn`.
- **Rotation Amount / Intensity | مقدار الدوران والشدة:**
  - **`Small` / `Strong` (`خفيف` / `قوي`)** في `Swing` و`Jump & Turn`.
  - **`Half Spin` / `Full Spin` / `Continuous` (`نصف دورة` / `دورة كاملة` / `مستمر`)** في `Turntable` (تُضبَط السرعة عبر `Duration` من `2.0s` إلى `12.0s` لحركة سينمائية هادئة).
- **Combined Sequence | الدمج مع Morph:**
  1. الشريحة 1: النموذج في المنتصف بحجم كبير + حركة `Turntable` مستمرة.
  2. الشريحة 2 (مكررة بـ `Ctrl+Shift+D`): النموذج مُصغَّر ومزاح لليسار ومدار بزاوية مختلفة + انتقال **`Transitions > Morph`**.
  3. عند الانتقال، ينزلق النموذج ويتحول حجمه وزاويته ثلاثية الأبعاد تلقائياً (`0.8s–1.2s`)، ويمكن تشغيل `Jump & Turn` بعد اكتمال المورف.

---

## 3. انتقال التحويل التدريجي (Morph) وقاعدة المطابقة `!!`
## Morph Transition, Camera Orbit & The `!!` Naming Rule

### أ) أوضاع Morph الثلاثة / Three Morph Modes (`ST_TransitionMorphOption`)
المسار: **`Transitions > Morph > Effect Options` | `انتقالات > تحويل تدريجي > خيارات التأثير`**

| الوضع (UI EN) | الوضع (UI AR) | قيمة OOXML (`p159:morph`) | النتيجة البصرية / Audience Sees |
|---|---|---|---|
| **Objects** | **كائنات** | `option="byObject"` | تحريك وتكبير وتدوير الأشكال والصور والنماذج ثلاثية الأبعاد بسلاسة (الافتراضي) |
| **Words** | **كلمات** | `option="byWord"` | تحريك الكلمات المشتركة بين شريحتين إلى مواقعها الجديدة وإظهار/إخفاء الكلمات الأخرى |
| **Characters** | **أحرف** | `option="byChar"` | تفكيك النص إلى حروف فردية تتحرك لتكوين كلمة جديدة (ممتاز لـ Anagrams والعناوين الديناميكية) |

### ب) قاعدة علامتَي التعجب `!!` (Custom Object Matching Rule)
بحسب توثيق Microsoft الرسمي (*Morph transition: Tips and tricks*):
- يقوم PowerPoint تلقائياً بمطابقة الكائنات المتشابهة المنسوخة بين شريحتين.
- **متى نحتاج `!!`؟** عند الرغبة في **إجبار كائنين مختلفين شكلاً** على التحول أحدهما إلى الآخر (مثل: دائرة في الشريحة 1 ← بطاقة مستطيلة أو مضلع في الشريحة 2، أو صورتين مختلفتين داخل نفس القالب).
- **القواعد الرسمية الإلزامية:**
  1. افتح **`Home > Select > Selection Pane`** (`Alt+F10`) | `الشريط الرئيسي > تحديد > جزء التحديد`.
  2. أعد تسمية الكائن في الشريحة **A** ليبدأ بـ `!!` متبوعاً بمعرّف فريد (مثال: `!!heroCard`).
  3. أعد تسمية الكائن المقابل في الشريحة **B** بـ **نفس الاسم حرفياً** (`!!heroCard` — مع حساسية التطابق النصي).
  4. **مطابقة `1:1` فريدة:** لا تكرر نفس الاسم `!!name` على شريحتين داخل نفس الشريحة الواحدة.
  5. **مطابقة النوع:** يجب أن يكون الكائنان من النوع ذاته غالباً (شكل مع شكل، صورة مع صورة) لتنجح عملية التشويه/الانتقال.
  6. طبّق **`Transitions > Morph`** على الشريحة **B** (وليس A!).

### ج) محاكاة دوران الكاميرا ثلاثي الأبعاد عبر Morph (3D Camera Orbit)
```mermaid
flowchart LR
  A["Slide A — Keyframe 1<br/>Model: Scale 100%, Y=0°, X=10°<br/>BG: Slight zoom 100%"] -->|"Transitions > Morph<br/>Duration: 1.00s | byObject"| B["Slide B — Keyframe 2<br/>Model: Scale 135%, Y=45°, X=22°<br/>BG: Zoom 112% + Shift Left"]
  B -->|"Transitions > Morph<br/>Duration: 0.90s | byObject"| C["Slide C — Keyframe 3<br/>Model: Scale 65% (Left), Y=-30°<br/>Content Card Enters from Right"]
```
- **سر الإحساس السينمائي (Parallax + Camera Feel):** لا تحرك النموذج ثلاثي الأبعاد فقط! كبّر الخلفية بنسبة `108%–115%` أو أزح طبقات العمق الثلاث (`BG` بسرعة `1x`, `Mid` بسرعة `1.6x`, `FG` بسرعة `2.2x`) في الشريحة B لتخلق عمق كاميرا حقيقي (Dolly Zoom / Orbit).

---

## 4. مخطط OOXML الرسمي لانتقال Morph (`[MS-PPTX]`)
وفق مواصفات **`[MS-PPTX]`** الصادرة عن Microsoft:
- **Namespace:** `http://schemas.microsoft.com/office/powerpoint/2015/09/main` (البادئة `p159`)
- **Complex Type:** `CT_MorphTransition` يحتوي على سمة إلزامية `option` من النوع `ST_TransitionMorphOption` (`byObject` | `byWord` | `byChar`).
- يُغلّف دائماً داخل `<mc:AlternateContent>` مع `<mc:Fallback><p:transition><p:fade/></p:transition></mc:Fallback>` للتوافق مع الإصدارات القديمة.

---

## 5. مسارات الحركة والـ Easing والجاذبية الفيزيائية
## Motion Paths, Smooth Start/End, Bounce End & Triggers

تُضبَط عبر: **`Animation Pane > Double-Click Effect > Effect Tab` | `جزء الحركة > نقر مزدوج > تبويب التأثير`**

| الإعداد (EN) | الإعداد (AR) | الدور الفيزيائي / Physics Behavior | القيم الموصى بها / Recommended Values |
|---|---|---|---|
| **Smooth start** | **بدء سلس** | تسارع تدريجي ناعم (Ease-In) يكسر الحركة الآلية الجافة | `0.10s – 0.25s` (15–25% من المدة) |
| **Smooth end** | **إنهاء سلس** | تباطؤ تدريجي أنيق قبل التوقف (Ease-Out) — الأكثر احترافية للعروض التنفيذية | `0.25s – 0.50s` (50–70% من المدة) |
| **Bounce end** | **إنهاء بالارتداد** | ارتداد فيزيائي مرن عند الوصول للنقطة النهائية | `0.20s – 0.40s` (مناسب للبطاقات والألعاب لا للتقارير الرسمية جداً) |

> **قاعدة تقنية مهمة:** مجموع `Smooth start + Smooth end` (أو `Smooth start + Bounce end`) **يجب ألا يتجاوز `Duration` الكلي للحركة**؛ ولا يُجمَع بين `Smooth end` و`Bounce end` معاً في نفس الحركة لأن لكل منهما سلوك توقف مختلفاً.

### المشغّلات (Triggers | مشغّلات)
المسار: **`Animations > Trigger > On Click of` | `حركات > مشغّل > عند النقر فوق`**
- تسمح بتشغيل حركة كائن `B` عند النقر على كائن `A` (دون التقدم للشريحة التالية).
- أساسية لبناء: القوائم الجانبية القابلة للطي، البطاقات المنبثقة (Modals)، أسئلة الاختبار التفاعلية مع تغذية راجعة مخفية، و`Bookmark Triggers` لتزامن الحركة مع علامات الصوت والفيديو.

---

## 6. معادلات توقيت الشلال الزمني (Waterfall Delay Choreography)

لإنتاج دخول متدرج متناسق لعناصر الشريحة (بطاقات KPI، أيقونات، أو صفوف بيانات) بدلاً من ظهورها دفعة واحدة:

| النمط / Pattern | المدة / `Duration` | التأخير التراكمي / `Delay` لكل عنصر `i` (`i = 0,1,2…`) | نوع البدء / `Start` | التأثير على المشاهد / Feeling |
|---|---:|---|---|---|
| **Rapid Executive Reveal** | `0.45s` | `i × 0.08s` (مثلاً `0.00, 0.08, 0.16, 0.24s`) | `With Previous` | حاد وسريع ومهني (McKinsey / Apple Keynote) |
| **Smooth Cascade Cards** | `0.65s` | `i × 0.12s` (`0.00, 0.12, 0.24, 0.36s`) | `With Previous` | سلس وأنيق مع `Smooth end: 0.45s` |
| **Hero Focus Sequence** | `0.80s` | العنوان `0.00s` → البطاقة الرئيسية `0.20s` → التفاصيل `0.45s` | `With Previous` | يوجّه عين الجمهور بالتسلسل الهرمي المطلوب |
| **Morph Transition** | `0.80s – 1.10s` | — (انتقال شريحة) | `On Click` أو `After 0.0s` | يتحول المشهد بسلاسة بدون إرباك أو بطء ممل |

> **نصيحة الأداء:** تجنّب أي مدة انتقال أو حركة تزيد عن `1.5s` في العروض التنفيذية (إلا في دوران `Turntable` الخلفي المستمر).

---

## 7. إرشادات النماذج ثلاثية الأبعاد الخفيفة (`.glb` / `.glTF` / `.fbx`)

| المعيار / Criterion | التوصية الرسمية / Official Guideline | السبب / Why |
|---|---|---|
| **أفضل صيغة ملف** | **`.glb`** (Binary glTF 2.0) | موصى بها من Microsoft؛ تدمج الهندسة والخامات (`Textures`) والحركات في ملف واحد مضغوط |
| **حالة `.fbx`** | استخدمها بحذر أو حوّلها إلى `.glb` | تدعم الحركات الهيكلية لكن بعض تحديثات أمان Office تقيّدها افتراضياً |
| **الصيغ الثابتة الأخرى** | `.obj`, `.3mf`, `.stl`, `.ply` | مدعومة للأشكال الثابتة؛ `.stl` و`.ply` لا يحملان ألواناً أو خامات |
| **حد الحجم** | لا يوجد حد رقمي ثابت رسمياً، لكن استهدف **`< 5–15 MB`** للنموذج الواحد | النماذج تُضمَّن بالكامل داخل ملف `.pptx`؛ تضخمها يسبب تباطؤ Morph وتقطّع العرض |
| **المضاعفات/الحركات المدمجة** | حتى **~18 مشهد حركة (Animation Clips)** داخل الملف الواحد | التشغيل/الإيقاف عبر **`Spacebar`**، والتنقل بين المشاهد عبر **`Ctrl+Tab`** أو قائمة `Scenes` |
| **تحسين المضلعات والخامات** | خفّض المضلعات (Low-Poly / Decimate) وقلّص الخامات إلى `1024×1024` أو `512×512` | يضمن عرض 60fps داخل PowerPoint على أجهزة الحاسوب العادية |

---

## 8. المراجع الرسمية / Official References

- Morph transition: Tips and tricks: https://support.microsoft.com/en-us/office/morph-transition-tips-and-tricks-bc7f48ff-f152-4ee8-9081-d3121788024f
- Use the Morph transition in PowerPoint: https://support.microsoft.com/office/use-the-morph-transition-in-powerpoint-8dd9c7bada-b74bc-4ff4-95a9-f5bf529f795e
- Get creative with 3D models: https://support.microsoft.com/office/get-creative-with-3d-models-b4923a10-f0ae-4ab6-b258-ba5e13d2a45d
- 3D animation effects in PowerPoint: https://support.microsoft.com/office/3d-animation-effects-in-powerpoint-744319d6-5cfa-4ebf-8461-8d070bdaff96
- Microsoft OpenSpecs `[MS-PPTX]` Reference (accessed via Microsoft Learn search for `CT_MorphTransition` & `ST_TransitionMorphOption` in namespace `http://schemas.microsoft.com/office/powerpoint/2015/09/main`).
