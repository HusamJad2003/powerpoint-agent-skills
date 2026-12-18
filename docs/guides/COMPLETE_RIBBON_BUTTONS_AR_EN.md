# موسوعة الأزرار الكاملة لـ Microsoft PowerPoint و Power BI (عربي + إنجليزي)
# Complete Ribbon Buttons, Panes & Shortcuts Encyclopedia — PowerPoint & Power BI (AR + EN)

> **المصدر / Source Basis:** موثّقة بالكامل وفق وثائق Microsoft الرسمية (`support.microsoft.com` و `learn.microsoft.com`) للنسخ الحديثة من Microsoft 365 PowerPoint Desktop و Power BI Desktop (Windows).
> **قاعدة القراءة / Click-Path Convention:** `English Tab > Group > Button | التبويب العربي > المجموعة > الزر`.
> **الهدف / Purpose:** دليل مرجعي عملي زرّاً بزر يوضّح **اسم الزر باللغتين، أين تجده، ما الذي يفعله، والنتيجة البصرية أو التحليلية المتوقعة**، مع جميع الاختصارات الأساسية.

---

## جدول المحتويات / Table of Contents

- [الجزء الأول: Microsoft PowerPoint — علامات التبويب الأساسية (9 تبويبات)](#الجزء-الأول-microsoft-powerpoint--علامات-التبويب-الأساسية)
- [الجزء الثاني: Microsoft PowerPoint — التبويبات السياقية والأجزاء الجانبية](#الجزء-الثاني-microsoft-powerpoint--التبويبات-السياقية-والأجزاء-الجانبية)
- [الجزء الثالث: Microsoft PowerPoint — اختصارات لوحة المفاتيح (42 اختصاراً)](#الجزء-الثالث-microsoft-powerpoint--اختصارات-لوحة-المفاتيح)
- [الجزء الرابع: Microsoft Power BI Desktop — الشريط الرئيسي (5 تبويبات)](#الجزء-الرابع-microsoft-power-bi-desktop--علامات-التبويب-الأساسية)
- [الجزء الخامس: محرر Power Query ومخطط النجمة والمرئيات التفاعلية](#الجزء-الخامس-محرر-power-query-ومخطط-النجمة-والمرئيات-التفاعلية)
- [الجزء السادس: مرجع سريع لدوال DAX واختصارات Power BI والمرئيات الذكية](#الجزء-السادس-مرجع-سريع-لدوال-dax-ومرئيات-الذكاء-الاصطناعي)
- [الجزء السابع: مصفوفة اختيار الزر الصحيح لتحقيق النتيجة المطلوبة](#الجزء-السابع-مصفوفة-النتائج-السريعة--أي-زر-تضغط)
- [المراجع الرسمية / Official Microsoft References](#المراجع-الرسمية--official-microsoft-references)

---

## الجزء الأول: Microsoft PowerPoint — علامات التبويب الأساسية

### 1.1 Home | الشريط الرئيسي
| المجموعة / Group | الزر (EN) | الزر (AR) | الاختصار | الوظيفة والنتيجة المتوقعة / Function & Expected Visual Result |
|---|---|---|---|---|
| Clipboard | Cut / Copy / Paste | قص / نسخ / لصق | `Ctrl+X` / `C` / `V` | نقل أو نسخ العناصر والنصوص مع خيارات لصق التنسيق أو لصق كصورة |
| Clipboard | **Format Painter** | **نسخ التنسيق** | `Ctrl+Shift+C` / `V` | نقرة واحدة لنسخ تنسيق عنصر واحد؛ **نقرتان** لقفله وتطبيقه على عدة عناصر متتالية حتى تضغط `Esc` |
| Slides | New Slide | شريحة جديدة | `Ctrl+M` | إضافة شريحة ترث تخطيطاتها وألوانها مباشرة من `Slide Master` |
| Slides | Layout / Reset | تخطيط / إعادة تعيين | — | تغيير تخطيط الشريحة دون حذف المحتوى؛ `Reset` يعيد العناصر إلى مواضعها الدقيقة في المخطط الرئيسي |
| Slides | **Section** | **مقطع** | — | تقسيم العرض إلى أقسام منطقية قابلة للطيّ والربط التلقائي مع **`Section Zoom`** |
| Font | Font / Size / B / I / U / S | خط / حجم / غامق / مائل / تسطير / يتوسطه خط | `Ctrl+B/I/U` | التحكم في الهوية الطباعية؛ يُفضّل خط `Dubai` أو `Cairo` للعربية و`Inter` / `Segoe UI` للإنجليزية |
| Font | Text Shadow (`S`) / Character Spacing (`AV`) | ظل النص / تباعد الأحرف | — | إضافة ظل خفيف لقراءة العنوان فوق صورة؛ زيادة تباعد الأحرف الإنجليزية (`Expanded`) تعطي مظهر العناوين السينمائية |
| Paragraph | Bullets / Numbering / Columns / Line Spacing | تعداد نقطي / ترقيم / أعمدة / تباعد الأسطر | — | ضبط هرمية القراءة؛ يوصى بتباعد أسطر `1.15–1.3` للفقرات التنفيذية |
| Paragraph | **Text Direction / RTL** | **اتجاه النص / من اليمين لليسار** | — | ضروري لضمان ترتيب علامات الترقيم والأقواس والنصوص المختلطة عربي/إنجليزي بدون انقلاب |
| Paragraph | Align Text / Convert to SmartArt | محاذاة النص / تحويل إلى SmartArt | — | محاذاة النص أعلى/وسط/أسفل داخل الشكل أو تحويل قائمة نقاط إلى مخطط فوري |
| Drawing | Shapes / Arrange / Quick Styles | أشكال / ترتيب / أنماط سريعة | — | رسم الأشكال الأساسية، فتح أوامر التجميع والمحاذاة، وتطبيق أنماط جاهزة |
| Drawing | Shape Fill / Outline / Effects | تعبئة / مخطط تفصيلي / تأثيرات الشكل | — | ضبط اللون، الشفافية، الظلال، التوهج، والحواف الناعمة (مع الوصول السريع إلى **Eyedropper / قطارة**) |
| Editing | Find / Replace / **Select > Selection Pane** | بحث / استبدال / **تحديد > جزء التحديد** | `Alt+F10` | فتح **جزء التحديد** لإدارة الطبقات وإعادة تسمية العناصر بـ **`!!name`** لتفعيل مطابقة Morph الذكية |

### 1.2 Insert | إدراج
| المجموعة / Group | الزر (EN) | الزر (AR) | الوظيفة والنتيجة المتوقعة / Function & Expected Visual Result |
|---|---|---|---|
| Slides | New Slide / Reuse Slides | شريحة جديدة / إعادة استخدام الشرائح | استيراد شرائح جاهزة من ملف `.pptx` آخر مع خيار `Keep source formatting` |
| Tables | Table | جدول | إدراج جدول قابل للتنسيق أو جدول Excel مضمّن للبيانات الحية |
| Images | Pictures (This Device / Stock / Online) | صور (هذا الجهاز / المخزون / عبر الإنترنت) | إضافة صور عالية الدقة دون فقدان الجودة |
| Images | Screenshot / Photo Album | لقطة شاشة / ألبوم صور | التقاط منطقة محددة من أي نافذة مفتوحة أو توليد عرض ألبوم صور تلقائي |
| Illustrations | Shapes / **Icons** | أشكال / **أيقونات** | إدراج أشكال متجهة وأيقونات SVG يمكن تلوينها وفصل أجزائها (`Convert to Shape`) |
| Illustrations | **3D Models** | **نماذج ثلاثية الأبعاد** | إدراج مجسمات `.glb / .glTF / .fbx / .obj` قابلة للتدوير الكامل بزاوية 360° وتحريكها بحركات 3D الأصلية |
| Illustrations | SmartArt / Chart | SmartArt / مخطط | إنشاء مخططات هيكلية أو رسوم بيانية مربوطة بـ Excel وقابلة للتحريك بالسلاسل (`By Series`) |
| Links | **Zoom** (`Summary`, `Section`, `Slide Zoom`) | **تكبير/تصغير** (`ملخص` / `مقطع` / `شريحة`) | إنشاء قائمة تنقّل تفاعلية غير خطية على نمط Prezi؛ النتيجة عند العرض: تكبير سلس نحو الشريحة المستهدفة مع خيار العودة تلقائياً (`Return to Zoom`) |
| Links | **Link (Hyperlink)** | **ارتباط** | اختصار `Ctrl+K`: ربط أي شكل أو نص بشريحة محددة أو موقع أو بريد أو ملف خارجي |
| Links | **Action** (`Mouse Click` / `Mouse Over`) | **إجراء** (`نقر بالماوس` / `مرور الماوس`) | تحويل الشكل إلى زر تطبيق حقيقي (مثلاً: القفز إلى شريحة بمجرد مرور المؤشر لبناء **Hover Zoom** أو تشغيل صوت/ماكرو) |
| Comments | Comment | تعليق | إضافة ملاحظات مراجعة مرتبطة بالعنصر |
| Text | Text Box / Header & Footer / WordArt / Date & Time / Slide Number / Object | مربع نص / رأس وتذييل / WordArt / التاريخ / رقم الشريحة / كائن | إدراج نصوص حرة وترقيم شرائح ديناميكي متزامن مع `Slide Master` |
| Symbols | Equation / Symbol | معادلة / رمز | كتابة معادلات رياضية واضحة أو إدراج رموز مثل `→`, `✓`, `×` |
| Media | Video / Audio / Screen Recording | فيديو / صوت / تسجيل الشاشة | تضمين فيديو خلفي/صوت مع **Audio Bookmarks** لتشغيل حلقات ومشغّلات متزامنة |

### 1.3 Design | تصميم
| المجموعة / Group | الزر (EN) | الزر (AR) | الوظيفة والنتيجة المتوقعة / Function & Expected Visual Result |
|---|---|---|---|
| Themes | Themes | نسق | تطبيق حزمة `.thmx` موحّدة (الألوان + الخطوط + التأثيرات) على كل الشرائح دفعة واحدة |
| Variants | Variants (`Colors`, `Fonts`, `Effects`, `Background Styles`) | أشكال مختلفة | تعديل لوحة الألوان أو الخطوط عالمياً وتحديث مئات الأشكال تلقائياً خلال ثانية واحدة |
| Customize | **Slide Size** | **حجم الشريحة** | اختيار `Widescreen 16:9` (`13.333" × 7.5"`) أو `Standard 4:3` أو أبعاد مخصصة (مثل بوستر أو كاروسيل Instagram) |
| Customize | **Format Background** | **تنسيق الخلفية** | فتح لوحة تنسيق الخلفية: لون خالص، تدرّج، صورة/مادة، نقش، مع خيار `Hide background graphics` |
| Designer | Designer (Design Ideas) | المصمم | اقتراحات تخطيط بصرية ذكية بالذكاء الاصطناعي في Microsoft 365 |

### 1.4 Transitions | انتقالات
| المجموعة / Group | الزر (EN) | الزر (AR) | الوظيفة والنتيجة المتوقعة / Function & Expected Visual Result |
|---|---|---|---|
| Transition to This Slide | **Morph** | **تحويل تدريجي (Morph)** | يحسب الفرق في الموضع والحجم والدوران والشفافية واللون والقص بين الشريحة السابقة والحالية ويحرّكه بسلاسة سينمائية |
| Transition to This Slide | Gallery (`None`, `Fade`, `Push`, `Wipe`, `Split`, `Reveal`…) | المعرض (بلا، تلاشي، دفع، مسح…) | انتقالات قياسية خفيفة عند عدم الحاجة لمطابقة كائنات |
| Transition to This Slide | **Effect Options** | **خيارات التأثير** | في **Morph**: اختيار نمط المطابقة: **`Objects`** (كائنات)، **`Words`** (كلمات)، أو **`Characters`** (أحرف) لتأثيرات تفكيك وإعادة تركيب النصوص |
| Timing | Sound / **Duration** / Apply To All | الصوت / **المدة** / تطبيق على الكل | سرعة الانتقال؛ القيم الذهبية للـ Morph هي **`0.60s – 1.20s`** (سلسة غير مملّة) |
| Timing | Advance Slide (`On Mouse Click` / `After`) | التقدم بالشريحة (`عند النقر` / `بعد`) | تشغيل تلقائي متتابع للشاشات الدعائية أو مقاطع الفيديو أو دورات التحميل المستمرة |

### 1.5 Animations | حركات
| المجموعة / Group | الزر (EN) | الزر (AR) | الوظيفة والنتيجة المتوقعة / Function & Expected Visual Result |
|---|---|---|---|
| Animation | Entrance / Emphasis / Exit / Motion Paths | دخول / توكيد / خروج / مسارات الحركة | إضافة حركة واحدة لكل فئة؛ عند الحاجة لحركة إضافية استخدم **`Add Animation`** وليس المعرض الرئيسي! |
| Animation | **3D Animations** | **حركات ثلاثية الأبعاد** | تظهر تلقائياً عند تحديد نموذج 3D: **`Arrive`** (وصول)، **`Turntable`** (دوران مستمر)، **`Swing`** (تأرجح)، **`Jump & Turn`** (قفز والتفاف)، **`Leave`** (مغادرة) |
| Animation | **Effect Options** | **خيارات التأثير** | ضبط الاتجاه أو المحور أو الشدة أو خيارات المخططات (`By Series` / `By Category`)؛ وفي مربع الحوار: **`Smooth Start` / `Smooth End` / `Bounce End`** |
| Advanced Animation | **Add Animation** | **إضافة حركة** | تكديس عدة حركات على نفس الكائن (مثلاً: `Fly In` ثم `Spin` ثم `Fade Out`) دون مسح الحركة السابقة |
| Advanced Animation | **Animation Pane** | **جزء الحركة** | عرض الخط الزمني الكامل للشريحة لتنظيم التداخل والارتداد والتأخير بدقة جزء من الثانية |
| Advanced Animation | **Trigger** (`On Click of` / `On Bookmark`) | **مشغّل** (`عند النقر فوق` / `عند الإشارة المرجعية`) | حجر الأساس للألعاب والاختبارات والقوائم الجانبية التفاعلية؛ يوقف الحركة حتى ينقر المستخدم عنصراً معيناً أو يصل الصوت لعلامة مرجعية |
| Advanced Animation | Animation Painter | ناسخ الحركة | نسخ جميع الحركات والتوقيتات والتأخيرات من كائن إلى آخر بنقرة واحدة |
| Timing | Start / **Duration** / **Delay** / Reorder | البدء / **المدة** / **التأخير** / إعادة ترتيب | ضبط `With Previous` + تأخيرات متصاعدة (`0.05s, 0.10s, 0.15s…`) لصنع تأثير **Waterfall Choreography** احترافي |

### 1.6 Slide Show | عرض الشرائح
| المجموعة / Group | الزر (EN) | الزر (AR) | الوظيفة والنتيجة المتوقعة |
|---|---|---|---|
| Start Slide Show | From Beginning (`F5`) / From Current (`Shift+F5`) | من البداية / من الشريحة الحالية | بدء العرض بملء الشاشة مع تشغيل جميع الحركات والانتقالات |
| Start Slide Show | Custom Slide Show | عرض شرائح مخصص | إنشاء نسخ فرعية من نفس الملف (مثلاً: نسخة تنفيذية 5 دقائق ونسخة تقنية 30 دقيقة) |
| Set Up | **Set Up Slide Show** (`Kiosk` / `Loop`) | **إعداد عرض الشرائح** | وضع **`Browsed at a kiosk (full screen)`** يمنع تخطي الشريحة بالنقر العشوائي ويُجبر المستخدم على استخدام أزرارك التفاعلية فقط |
| Set Up | Hide Slide / Rehearse Timings / Record | إخفاء شريحة / أوقات التمرين / تسجيل | إبقاء شرائح احتياطية للأسئلة (`Q&A`) جاهزة دون ظهورها في التسلسل الافتراضي |
| Monitors | Use Presenter View | استخدام طريقة عرض مقدم العرض | عرض الملاحظات والمؤقت والشريحة القادمة على شاشة المتحدث فقط |

### 1.7 Record | تسجيل
| المجموعة / Group | الزر (EN) | الزر (AR) | الوظيفة والنتيجة المتوقعة |
|---|---|---|---|
| Record | From Current Slide / From Beginning | من الشريحة الحالية / من البداية | تسجيل الشرح الصوتي والفيديو والحبر الرقمي مع حفظ التوقيتات |
| Record | **Cameo** / Screenshot / Screen Recording | **ظهور الكاميرا (Cameo)** / لقطة شاشة / تسجيل الشاشة | إدراج بث الكاميرا الحي داخل شكل دائري أو سداسي **قابل للتحريك مع Morph** بين الشرائح |
| Save | Save as Show (`.ppsx`) / **Export to Video (`.mp4`)** | حفظ كعرض / **تصدير إلى فيديو** | تصدير العرض كفيديو `1080p / 4K` مع الاحتفاظ الكامل بحركات 3D وMorph |

### 1.8 Review | مراجعة
| المجموعة / Group | الزر (EN) | الزر (AR) | الوظيفة والنتيجة المتوقعة |
|---|---|---|---|
| Proofing | Spelling / Thesaurus | تدقيق إملائي / قاموس المرادفات | تصحيح الأخطاء اللغوية قبل التسليم |
| Accessibility | **Check Accessibility** | **التحقق من إمكانية الوصول** | فحص تباين الألوان، غياب `Alt Text` للصور، وترتيب القراءة للشاشات المساعدة |
| Language | Translate / Language | ترجمة / اللغة | تثبيت لغة التدقيق (`ar-SA` أو `en-US`) لكل عنصر نصي |
| Comments | New Comment / Show Comments | تعليق جديد / إظهار التعليقات | إدارة الملاحظات والتعديلات بين أعضاء الفريق |
| Compare | Compare / Accept / Reject | مقارنة / قبول / رفض | مقارنة نسختين من الملف ودمج التعديلات بأمان |

### 1.9 View | عرض
| المجموعة / Group | الزر (EN) | الزر (AR) | الوظيفة والنتيجة المتوقعة |
|---|---|---|---|
| Presentation Views | Normal / Outline / Slide Sorter / Notes / Reading | عادي / مخطط تفصيلي / فرز الشرائح / ملاحظات / قراءة | التبديل السريع بين أوضاع التصميم والترتيب والمراجعة |
| Master Views | **Slide Master** / Handout / Notes Master | **الشكل الرئيسي للشرائح** / النشرة / الملاحظات الرئيسية | التحكم المركزي في الشعارات، التذييلات، أرقام الصفحات، والألوان لجميع الشرائح |
| Show | **Ruler / Gridlines / Guides / Notes** | **المسطرة / خطوط الشبكة / خطوط الإرشاد / الملاحظات** | ضمان محاذاة بصرية دقيقة بالبكسل وبناء شبكة تصميم متسقة (Margins + Columns) |
| Zoom | Zoom / Fit to Window | تكبير/تصغير / احتواء ضمن النافذة | التحكم في مستوى تقريب مساحة العمل |
| Color/Grayscale | Color / Grayscale / Black & White | ألوان / تدرج الرمادي / أبيض وأسود | اختبار وضوح التباين عند الطباعة بالأبيض والأسود |
| Window / Macros | New Window / Arrange All / **Macros (`Alt+F8`)** | نافذة جديدة / ترتيب الكل / **وحدات الماكرو** | تحرير شريحتين متقابلتين في نفس الوقت أو تشغيل أتمتة VBA |

---

## الجزء الثاني: Microsoft PowerPoint — التبويبات السياقية والأجزاء الجانبية

### 2.1 Slide Master | الشكل الرئيسي للشرائح
*(المسار: `View > Slide Master | عرض > الشكل الرئيسي للشرائح`)*
- **Edit Master:** إدراج شريحة رئيسية (`Insert Slide Master`)، إدراج تخطيط (`Insert Layout`)، إعادة تسمية، أو تثبيت (`Preserve`).
- **Master Layout:** إظهار/إخفاء العنوان، التذييل، التاريخ، ورقم الشريحة.
- **Insert Placeholder | إدراج عنصر نائب:** (`Content`, `Text`, `Picture`, `Chart`, `Table`, `SmartArt`, `Media`, `Online Image`) — يُستخدم لصناعة **قوالب الصور ذات الأشكال المخصصة** (مثلاً عنصر نائب على شكل خريطة أو دائرة تتعبأ تلقائياً بأي صورة تسقطها داخلها).
- **Edit Theme:** ضبط `Colors` و`Fonts` و`Effects` و`Background Styles` مركزياً.
- **Close Master View:** العودة لتحرير الشرائح العادية.

### 2.2 Shape Format | تنسيق الشكل + أسرار Merge Shapes
*(يظهر عند تحديد شكل أو أكثر)*

#### أوامر `Merge Shapes | دمج الأشكال` (حدد شكلين أو أكثر بالضغط على `Ctrl` — سطح المكتب فقط):
| الأمر (EN) | الأمر (AR) | النتيجة البصرية الدقيقة / Visual Result | قاعدة الترتيب الحاسمة |
|---|---|---|---|
| **Union** | **اتحاد** | دمج الشكلين في جسم واحد متصل بلا خطوط داخلية | يأخذ تنسيق الشكل **المحدد أولاً** |
| **Combine** | **ضم** | دمج الشكلين مع **تفريغ مساحة التداخل** (نافذة شفافة مثقوبة) | ممتاز للأقنعة وإظهار الخلفية من داخل نص أو شكل |
| **Fragment** | **تجزئة** | تقطيع جميع المساحات عند حدود التقاطع إلى قطع مستقلة تماماً | **الأقوى على الإطلاق** لصنع **`Text Masking`** والإنفوجرافيك المخصص |
| **Intersect** | **تقاطع** | الإبقاء فقط على المنطقة المشتركة بين الشكلين وحذف كل ما سواها | يُستخدم لقص صورة داخل نص أو داخل شكل مركّب |
| **Subtract** | **طرح** | اقتطاع الشكل الثاني (واللاحقة) من جسم الشكل الأول | **الترتيب حاسم 100%!** الشكل الذي تنقر عليه أولاً هو الذي يبقى منه الباقي |

#### بقية أدوات `Shape Format`:
- **Edit Shape > Edit Points | تحرير النقاط:** تحرير العقد ومقابض بيزييه (Bezier Handles) لصنع منحنيات وموجات عضوية.
- **Shape Fill > Eyedropper | تعبئة > قطارة:** التقاط أي لون من أي مكان على الشاشة (حتى خارج نافذة PowerPoint!) — اضغط مع السحب للخروج من النافذة.
- **Shape Effects:** `Shadow`, `Reflection`, `Glow`, `Soft Edges` (حواف ناعمة لإنشاء **`Frosty Edge / Glassmorphism`**), **`Bevel`** و**`3-D Rotation`** لتحويل الأشكال المسطحة إلى مجسمات ثلاثية الأبعاد دون Blender.
- **Arrange > Align & Distribute | ترتيب > محاذاة وتوزيع:** `Align Left/Center/Right`, `Top/Middle/Bottom`, **`Distribute Horizontally` (توزيع أفقي متساوٍ)**, **`Distribute Vertically` (توزيع عمودي متساوٍ)**, مع التبديل بين `Align to Slide` و`Align Selected Objects`.

### 2.3 Picture Format | تنسيق الصورة
| الزر (EN) | الزر (AR) | النتيجة البصرية المتوقعة |
|---|---|---|
| **Remove Background** | **إزالة الخلفية** | عزل العنصر الرئيسي تلقائياً وإزالة الخلفية باستخدام `Mark Areas to Keep` و`Mark Areas to Remove` |
| **Transparency** | **الشفافية** | تحويل شفافية الصورة مباشرة (`0%–95%`) لصنع طبقات زجاجية وخلفيات هادئة دون الحاجة لإدراجها داخل شكل |
| **Corrections / Color / Artistic Effects** | **تصحيحات / اللون / تأثيرات فنية** | رفع التباين، إضافة `Blur` لتأثير الزجاج الضبابي (`Glassmorphism`)، أو تحويل الصورة للرمادي/الذهبي |
| **Crop > Crop to Shape** | **قص > قص إلى شكل** | تحويل الصورة الفوتوغرافية إلى دائرة أو سداسي أو معيّن أو قوس |
| **Crop > Fill / Fit / Aspect Ratio** | **تعبئة / احتواء / نسبة العرض إلى الارتفاع** | ملء الإطار بدون تشويه أو مطّ أبعاد الصورة |
| **Compress Pictures** | **ضغط الصور** | تقليل حجم الملف النهائي (`HD 330/220/150/96 ppi`) وحذف الأجزاء المقصوصة المخفية |

### 2.4 3D Model Format | تنسيق النموذج ثلاثي الأبعاد
*(يظهر عند تحديد ملف `.glb / .glTF / .fbx / .obj`)*
- **3D Model Views | طرق عرض النموذج:** زوايا جاهزة فورية (Front, Back, Left, Right, Top, Bottom, Isometric) لضبط شريحتَي Morph بدقة.
- **Pan & Zoom | التحريك والتكبير/التصغير:** تحريك المجسم وتقريبه **داخل إطاره المحدّد** للتركيز على تفصيل محدد دون تغيير حجم الإطار.
- **Reset 3D Model | إعادة تعيين النموذج:** إرجاع زاوية الدوران أو الزاوية والحجم إلى الأصل.
- **Scenes | المشاهد:** يظهر فقط للنماذج المتحركة (Animated `.glb/.fbx`) للتبديل بين المقاطع الحركية المدمجة (`Ctrl+Tab` للتنقل و`Spacebar` للتشغيل/الإيقاف).

### 2.5 الأجزاء الجانبية الحرجة / Critical Task Panes
1. **Selection Pane | جزء التحديد (`Alt+F10`):** التحكم في ترتيب الطبقات (`Z-order`)، إخفاء العناصر مؤقتاً أثناء التحرير، وتسمية العناصر بالبادئة **`!!`** (مثل `!!hero_card`) لإجبار Morph على مطابقتها حتى لو تغيّر محتواها أو نوعها.
2. **Animation Pane | جزء الحركة:** الخط الزمني الدقيق؛ نقر مزدوج على أي حركة يفتح نافذة `Effect Options` (`Smooth Start`, `Smooth End`, `Bounce End`, `Auto-reverse`) وتبويب `Timing` (`Repeat`, `Rewind`, `Triggers`).
3. **Format Shape / Background Pane (`Ctrl+1` أو نقر يمين):** أعمق لوحة تحكم في PowerPoint — تضم `Gradient Stops`, `Transparency`, `Shadow Blur/Distance`, `Soft Edges`, `3-D Format (Bevel/Depth/Material/Lighting)`, و`3-D Rotation (X/Y/Z/Perspective)`.

---

## الجزء الثالث: Microsoft PowerPoint — اختصارات لوحة المفاتيح

### أ) التحرير والبناء (26 اختصاراً)
| الاختصار | الوظيفة (EN) | الوظيفة (AR) |
|---|---|---|
| `Ctrl+N` / `Ctrl+O` / `Ctrl+S` | New / Open / Save | جديد / فتح / حفظ |
| `Ctrl+M` | New slide | شريحة جديدة |
| `Ctrl+Shift+D` | Duplicate slide | تكرار الشريحة المحددة |
| `Ctrl+D` | Duplicate object (keeps offset!) | تكرار الكائن مع حفظ الإزاحة |
| `Ctrl+Z` / `Ctrl+Y` | Undo / Redo | تراجع / إعادة |
| `Ctrl+C` / `Ctrl+X` / `Ctrl+V` | Copy / Cut / Paste | نسخ / قص / لصق |
| `Ctrl+Shift+C` / `Ctrl+Shift+V` | Copy / Paste formatting | نسخ / لصق التنسيق فقط |
| `Ctrl+A` | Select all | تحديد الكل |
| `Ctrl+K` | Insert hyperlink | إدراج ارتباط تشعبي |
| `Ctrl+G` / `Ctrl+Shift+G` | Group / Ungroup | تجميع / فك التجميع |
| `Ctrl+Shift+]` / `Ctrl+Shift+[` | Bring to front / Send to back | إحضار للمقدمة / إرسال للخلفية |
| `Ctrl+]` / `Ctrl+[` | Bring forward / Send backward | تقديم خطوة / إرجاع خطوة |
| `Alt+F10` | Toggle Selection Pane | إظهار/إخفاء جزء التحديد |
| `Shift+F9` / `Alt+F9` | Gridlines / Guides | خطوط الشبكة / خطوط الإرشاد |
| `Shift+Arrow` | Resize slightly | تعديل الحجم بخطوات صغيرة |
| `Ctrl+Arrow` | Nudge pixel-by-pixel | تحريك دقيق جداً |
| `Ctrl+Drag` | Duplicate while dragging | نسخ أثناء السحب |
| `Shift+Drag` | Lock axis / aspect ratio | تقييد المحور أو حفظ النسبة |
| `Ctrl+Shift+Drag` | Copy along straight axis | نسخ على استقامة واحدة |
| `Alt+F8` | Open Macros (VBA) | فتح نافذة الماكرو |

### ب) تنسيق النصوص (6 اختصارات)
| الاختصار | الوظيفة (EN) | الوظيفة (AR) |
|---|---|---|
| `Ctrl+B` / `Ctrl+I` / `Ctrl+U` | Bold / Italic / Underline | غامق / مائل / تسطير |
| `Ctrl+T` | Font dialog | نافذة الخط المتقدمة |
| `Ctrl+Shift+>` / `Ctrl+Shift+<` | Increase / Decrease font size | تكبير / تصغير حجم الخط |
| `Ctrl+L` / `Ctrl+E` / `Ctrl+R` / `Ctrl+J` | Left / Center / Right / Justify | يسار / توسيط / يمين / ضبط |
| `Shift+F3` | Cycle letter case | تبديل حالة الأحرف الإنجليزية |

### ج) أثناء عرض الشرائح (12 اختصاراً)
| الاختصار | الوظيفة (EN) | الوظيفة (AR) |
|---|---|---|
| `F5` / `Shift+F5` | From Beginning / Current Slide | من البداية / من الحالية |
| `Space` / `Enter` / `Page Down` | Next step / slide | الخطوة أو الشريحة التالية |
| `Backspace` / `Page Up` | Previous step / slide | الخطوة أو الشريحة السابقة |
| `<N> + Enter` | Jump to slide N | القفز المباشر للشريحة رقم N |
| `B` / `.` | Black screen | شاشة سوداء مؤقتة للتركيز على المتحدث |
| `W` / `,` | White screen | شاشة بيضاء مؤقتة |
| `Ctrl+P` / `Ctrl+L` / `Ctrl+A` | Pen / Laser Pointer / Arrow | قلم / ليزر / سهم |
| `E` | Erase ink | مسح الرسم على الشاشة |
| `Esc` | End slide show | إنهاء العرض |

---

## الجزء الرابع: Microsoft Power BI Desktop — علامات التبويب الأساسية

### 4.1 Home | الشريط الرئيسي
| الزر (EN) | الزر (AR) | الوظيفة والنتيجة المتوقعة |
|---|---|---|
| Get data / Excel workbook / SQL Server | الحصول على البيانات | الاتصال بمصادر البيانات المحلية والسحابية |
| **Transform data** | **تحويل البيانات** | فتح **محرر Power Query** لتنظيف وتشكيل البيانات قبل تحميلها للنموذج |
| Refresh | تحديث | إعادة استيراد البيانات وإعادة احتساب جميع المقاييس |
| New visual / Text box / More visuals | عنصر مرئي جديد / مربع نص | إضافة مرئيات أصلية أو استيراد مرئيات مخصصة من AppSource |
| **New measure / Quick measure** | **مقياس جديد / مقياس سريع** | إنشاء مقاييس DAX صريحة (يفضل حفظها كلها داخل جدول **`_Measures`**) |
| Publish | نشر | رفع التقرير والنموذج الدلالي إلى Power BI Service |

### 4.2 Insert | إدراج
- **New page (`صفحة جديدة`):** صفحة فارغة أو مكررة (`Duplicate page`).
- **AI Visuals (`المرئيات الذكية`):** `Q&A` (أسئلة باللغة الطبيعية)، **`Key influencers` (العوامل المؤثرة الرئيسية)**، **`Decomposition tree` (شجرة التحليل)**، `Smart Narrative` (السرد النصي التلقائي).
- **Elements (`العناصر`):** `Text box`، **`Buttons` (`Back`, `Blank`, `Bookmark Navigator`, `Page Navigator`, `Apply all slicers`, `Clear all slicers`)**، `Shapes`، `Image`.

### 4.3 Modeling | النمذجة
- **Manage relationships | إدارة العلاقات:** إنشاء وتعديل وفحص العلاقات (`1:*` وأحادي الاتجاه `Single`).
- **Calculations:** `New measure` (مقياس ديناميكي يُحسب وقت التفاعل)، `New column` (عمود محسوب يُخزَّن في الذاكرة)، `New table` (جدول محسوب مثل جدول التاريخ).
- **New parameter > Fields | معلمات الحقول (Field Parameters):** يُولّد جدول DAX بدالة `NAMEOF()` يسمح للمستخدم بتبديل **المقياس أو البُعد** في نفس الرسم البياني باستخدام Slicer واحد!
- **Security:** `Manage roles` (أمان مستوى الصفوف **RLS**) و`View as` (اختبار صلاحيات كل دور فوراً).

### 4.4 View | عرض
- **Themes | النسق:** استيراد ملفات JSON Themes للتحكم الفوري في خطوط وألوان وتباين كامل التقرير (الوضع الداكن/الزجاجي).
- **Page view | طريقة عرض الصفحة:** `Fit to page` / `Fit to width` / `Actual size`.
- **Mobile layout | تخطيط الهاتف المحمول:** تصميم نسخة عمودية مخصصة لتطبيق Power BI على الجوال.
- **Show panes | إظهار الأجزاء:** `Filters` (عوامل التصفية)، **`Bookmarks` (الإشارات المرجعية)**، **`Selection` (التحديد)**، **`Performance analyzer` (محلل الأداء)**، **`Sync slicers` (مزامنة المقسمات عبر الصفحات)**.

### 4.5 Optimize | تحسين
| الزر (EN) | الزر (AR) | النتيجة المتوقعة |
|---|---|---|
| **Pause visuals** | **إيقاف العناصر المرئية مؤقتاً** | يمنع تجمّد الواجهة عند تعديل عدة فلاتر أو حقول في نماذج ضخمة أو `DirectQuery` |
| **Refresh visuals** | **تحديث العناصر المرئية** | تحديث لمرة واحدة فقط دون إيقاف وضع التجميد |
| **Optimization presets** | **إعدادات التحسين المسبقة** | تبديل فوري بين `Interactivity` و`Query reduction` |
| **Apply all / Clear all slicers** | **تطبيق الكل / مسح جميع المقسمات** | جمع اختيارات المستخدم وتنفيذ استعلام واحد فقط عند الضغط على الزر |
| **Performance analyzer** | **محلل الأداء** | قياس زمن DAX وزمن الرسم بالملي ثانية لكل عنصر مرئي مع زر `Copy query` |

---

## الجزء الخامس: محرر Power Query ومخطط النجمة والمرئيات التفاعلية

### 5.1 أزرار محرر Power Query (`Transform data`)
| الأداة (EN) | الأداة (AR) | المسار | النتيجة التحويلية المتوقعة |
|---|---|---|---|
| **Unpivot Columns / Other Columns** | **إلغاء تبديل الأعمدة / الأخرى** | `Transform > Any Column` | تحويل الأعمدة العرضية (`Jan, Feb, Mar…`) إلى صفوف معيارية (`Attribute`, `Value`) صالحة لمخطط النجمة |
| **Merge Queries** | **دمج الاستعلامات** | `Home > Combine` | مثل `SQL JOIN` — جلب أعمدة إضافية من جدول آخر باستخدام مفتاح مشترك |
| **Append Queries** | **إلحاق الاستعلامات** | `Home > Combine` | مثل `SQL UNION` — دمج صفوف عدة ملفات/أشهر متطابقة الأعمدة عمودياً |
| **Split Column** | **تقسيم العمود** | `Home/Transform > Split Column` | تقسيم عمود نصي حسب محدّد (Delimiter) أو عدد أحرف أو تغيّر الحالة |
| **Group By** | **تجميع حسب** | `Home/Transform > Group By` | تلخيص البيانات (`Sum`, `Count`, `Min`, `Max`, `All Rows`) قبل تحميلها للنموذج |
| **Data Types** | **أنواع البيانات** | أيقونة رأس العمود / `Transform` | تحديد النوع الدقيق (`Whole Number`, `Fixed Decimal`, `Date`, `Text`) لتقليص الحجم وتسريع الحساب |

### 5.2 عرض النموذج ومخطط النجمة (`Model View & Star Schema`)
- **Cardinality:** التزم بـ **`One-to-many (1:*)`** من جداول الأبعاد (`Dim*`) إلى جدول الحقائق (`Fact*`).
- **Cross-filter direction:** اجعلها **`Single` (أحادي الاتجاه)** دائماً لتفادي الغموض وتراجع الأداء.
- **Date Table:** أنشئ جدول تواريخ متصلاً دون فجوات، ثم انقر يميناً واختر **`Mark as date table`** لتعمل دوال الذكاء الزمني بدقة.

### 5.3 الإشارات المرجعية (`Bookmarks`) + التحديد (`Selection`) + الحسابات المرئية
- **بناء قائمة فلاتر منبثقة (Collapsible Slicer Drawer):**
  1. جمّع الفلاتر وخلفية اللوحة في `Selection Pane`.
  2. أنشئ إشارتين مرجعيتين: `Filters_Open` (مرئية) و`Filters_Closed` (مخفية).
  3. **ملاحظة حاسمة:** ألغِ تفعيل خيار **`Data`** على الإشارتين وفعّل فقط **`Display`** و**`Selected visuals`** حتى لا تضيع فلاتر المستخدم عند فتح/إغلاق القائمة!
  4. اربط زر الفتح/الإغلاق عبر `Action > Type: Bookmark`.
- **Visual Calculations | الحسابات المرئية:** تُكتَب مباشرة على العنصر المرئي (`RUNNINGSUM`, `MOVINGAVERAGE`) وتعمل على القيم الظاهرة والمجمّعة فقط دون تعقيد النموذج.

---

## الجزء السادس: مرجع سريع لدوال DAX ومرئيات الذكاء الاصطناعي

| الدالة | الاستخدام النموذجي | النتيجة المتوقعة |
|---|---|---|
| `CALCULATE` | `CALCULATE([Total Sales], DimProduct[Category]="Bikes")` | تعديل سياق التصفية وتحويل سياق الصف |
| `SUMX` | `SUMX(FactSales, FactSales[Qty] * FactSales[UnitPrice])` | حساب تكراري صفاً بصف ثم الجمع |
| `AVERAGEX` | `AVERAGEX(VALUES(DimDate[Month]), [Total Sales])` | متوسط تكراري على مستوى البُعد المحدد |
| `SWITCH(TRUE())` | `SWITCH(TRUE(), [Margin]>=0.3,"High", [Margin]>=0.15,"Med","Low")` | بديل مقروء وسهل الصيانة عن `IF` المتداخلة |
| `LOOKUPVALUE` | `LOOKUPVALUE(T[Val], T[Key], [Key], "N/A")` | بحث متعدد الشروط عند غياب علاقة مباشرة |
| `VAR / RETURN` | تخزين القيم الوسيطة داخل متغيرات | تسريع التنفيذ (تقييم المتغير مرة واحدة) وتسهيل القراءة |
| `SAMEPERIODLASTYEAR` | `CALCULATE([Total Sales], SAMEPERIODLASTYEAR(DimDate[Date]))` | مقارنة العام الحالي بنفس الفترة من العام السابق (YoY) |
| `TOTALYTD` | `TOTALYTD([Total Sales], DimDate[Date])` | المجموع التراكمي منذ بداية السنة المالية |
| `DATESINPERIOD` | `DATESINPERIOD(DimDate[Date], MAX(DimDate[Date]), -3, MONTH)` | نافذة زمنية متحركة (آخر 3 أشهر/30 يوماً) |

### المرئيات بالذكاء الاصطناعي و PBIP / TMDL
- **Key Influencers (`العوامل المؤثرة الرئيسية`):** يكتشف العوامل الأكثر رفعاً أو خفضاً لنتيجة معينة ويرتّب الشرائح المؤثرة (`Top Segments`).
- **Decomposition Tree (`شجرة التحليل`):** تحليل السبب الجذري (`Root-Cause Analysis`) عبر أبعاد متعددة مع خيار الذكاء الاصطناعي `High value / Low value`.
- **PBIP + TMDL:** حفظ المشاريع كملفات نصية صالحة لـ `Git` وتحرير المقاييس والجداول جماعياً داخل **TMDL View**.

---

## الجزء السابع: مصفوفة النتائج السريعة — أي زر تضغط؟

| النتيجة التي تريدها / Desired Result | الأداة | المسار السريع (EN \| AR) |
|---|---|---|
| قص صورة داخل نص مفرّغ | PowerPoint | `Shape Format > Merge Shapes > Fragment / Intersect` \| تنسيق الشكل > دمج الأشكال |
| حركة كاميرا 3D بين شريحتين | PowerPoint | `Transitions > Morph` + `Selection Pane` (`!!name`) \| تحويل تدريجي + جزء التحديد |
| تدوير مجسم 3D باستمرار | PowerPoint | `Animations > 3D > Turntable` \| حركات > ثلاثي الأبعاد > تدوير |
| قائمة جانبية تفاعلية أو اختبار | PowerPoint | `Animations > Trigger > On Click of` \| حركات > مشغّل |
| تنقّل سينمائي غير خطي بين الفصول | PowerPoint | `Insert > Zoom > Summary / Section Zoom` \| إدراج > تكبير/تصغير |
| تحويل جدول شهور عرضي لتحليل نظيف | Power BI | `Transform data > Transform > Unpivot Other Columns` \| إلغاء تبديل الأعمدة الأخرى |
| تبديل المقياس داخل نفس الرسم البياني | Power BI | `Modeling > New parameter > Fields` \| النمذجة > معلمة جديدة > الحقول |
| قائمة فلاتر جانبية لا تصفّر اختيارات المستخدم | Power BI | `View > Bookmarks` (عطّل `Data`، فعّل `Display` + `Selected visuals`) |
| تسريع تعديل لوحة متصلة بـ DirectQuery | Power BI | `Optimize > Pause visuals` \| تحسين > إيقاف العناصر المرئية مؤقتاً |

---

## المراجع الرسمية / Official Microsoft References

**PowerPoint:**
- Morph transition: https://support.microsoft.com/en-us/office/morph-transition-tips-and-tricks-bc7f48ff-f152-4ee8-9081-d3121788024f
- Zoom for PowerPoint: https://support.microsoft.com/en-us/office/use-zoom-for-powerpoint-to-bring-your-presentation-to-life-9d6c12ad-f7ea-47cf-a1fb-b1b792978935
- Merge Shapes: https://support.microsoft.com/en-us/office/draw-a-picture-by-combining-and-merging-shapes-64935455-1208-4f8b-b22c-a2c0e062b938
- Remove Background: https://support.microsoft.com/en-us/office/remove-the-background-of-a-picture-in-office-cc6168df-fdf0-4b4e-b22f-d2b09f43af8f
- Crop to Shape: https://support.microsoft.com/en-us/office/crop-a-picture-to-fit-in-a-shape-85484869-7bf1-41ce-b8fb-b73752abd69c
- 3D Models: https://support.microsoft.com/office/get-creative-with-3d-models-b4923a10-f0ae-4ab6-b258-ba5e13d2a45d
- 3D Animation Effects: https://support.microsoft.com/office/3d-animation-effects-in-powerpoint-744319d6-5cfa-4ebf-8461-8d070bdaff96
- Create Shortcuts: https://support.microsoft.com/en-us/office/use-keyboard-shortcuts-to-create-powerpoint-presentations-ebb3d20e-dcd4-444f-a38e-bb5c6ed180f4
- Deliver Shortcuts: https://support.microsoft.com/en-us/office/use-keyboard-shortcuts-to-deliver-powerpoint-presentations-1524ffce-bd2a-45f4-9a7f-f18b992b93a0

**Power BI & DAX:**
- Star Schema Guidance (EN): https://learn.microsoft.com/en-us/power-bi/guidance/star-schema
- Star Schema Guidance (AR): https://learn.microsoft.com/ar-sa/power-bi/guidance/star-schema
- Date Tables Guidance: https://learn.microsoft.com/en-us/power-bi/guidance/model-date-tables
- Power Query UI: https://learn.microsoft.com/en-us/power-query/power-query-ui
- Unpivot Columns: https://learn.microsoft.com/en-us/power-query/unpivot-column
- Merge Queries: https://learn.microsoft.com/en-us/power-query/merge-queries-overview
- Append Queries: https://learn.microsoft.com/en-us/power-query/append-queries
- Bookmarks: https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-bookmarks
- Buttons: https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-buttons
- Field Parameters: https://learn.microsoft.com/en-us/power-bi/create-reports/power-bi-field-parameters
- Visual Calculations: https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-visual-calculations-overview
- Optimize Ribbon: https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-optimize-ribbon
- Performance Analyzer: https://learn.microsoft.com/en-us/power-bi/create-reports/performance-analyzer
- DAX Function Reference: https://learn.microsoft.com/en-us/dax/dax-function-reference
- Key Influencers: https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-influencers
- Decomposition Tree: https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-decomposition-tree
- TMDL View: https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-tmdl-view
- Power BI Projects (PBIP): https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-overview
