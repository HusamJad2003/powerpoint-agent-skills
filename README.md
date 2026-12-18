# Power Skills Hub — مركز مهارات العروض التقديمية و Power BI والتقارير للوكلاء الذكيين

**مكتبة مفتوحة المصدر ثنائية اللغة (عربي + إنجليزي) تضم 24 مهارة مستقلة ومتخصصة لوكلاء الذكاء الاصطناعي (`SKILL.md`) عبر 6 مجالات رئيسية:** تصميم PowerPoint الاحترافي، الموشن جرافيكس ثلاثي الأبعاد البسيط (`Simple 3D Motion Graphics`)، انتقالات Morph السينمائية، العروض والألعاب التفاعلية، أتمتة الذكاء الاصطناعي و`python-pptx`/OOXML، نمذجة Power BI ولغة DAX، كتابة التقارير التنفيذية والأكاديمية، ولوحات Excel.

> **A Bilingual (Arabic + English) 24-Skill AI Agent Hub** engineered for **Antigravity, Claude Code, Codex, and any `SKILL.md`-compatible coding or productivity agent** — grounded in official Microsoft PowerPoint, Power BI, DAX, and OOXML documentation plus open-source Agent-Skill architecture patterns.

[![Skills](https://img.shields.io/badge/AI%20Agent%20Skills-24%20Standalone-0EA5E9?style=flat-square)](#فهرس-الـ-24-مهارة-حسب-المجال--complete-24-skill-catalog)
[![Domains](https://img.shields.io/badge/Domains-6-F59E0B?style=flat-square)](#فهرس-الـ-24-مهارة-حسب-المجال--complete-24-skill-catalog)
[![Language](https://img.shields.io/badge/Language-AR%20%2B%20EN-10B981?style=flat-square)](#)
[![License](https://img.shields.io/badge/License-MIT-64748B?style=flat-square)](LICENSE)

---

## لماذا Power Skills Hub؟ / Key Highlights

- **24 مهارة مستقلة عالية التركيز (`Single-Responsibility Skills`):** كل مهارة تغطي تقنية واضحة ومحددة مع ملف `SKILL.md` مختصر وملف مرجعي عميق `references/` قابل للتحميل التدريجي (`Progressive Disclosure`).
- **مسارات نقر رسمية ثنائية اللغة (`AR + EN`):** كل وصف أداة يستخدم الاسم الرسمي باللغتين — مثال: `Shape Format > Merge Shapes > Fragment | تنسيق الشكل > دمج الأشكال > تجزئة` — مع توضيح **النتيجة البصرية المتوقعة**.
- **موثّقة وفق معايير Microsoft الرسمية و GitHub:** تضم مراجع مباشرة لوثائق `support.microsoft.com` و`learn.microsoft.com` وبنية `[MS-PPTX]` لانتقالات `p159:morph` ومخططات `Star Schema` و`PBIP/TMDL`.
- **عرض تطبيقي جاهز من 14 شريحة (`16:9` + `RTL` + `Morph`):** مبني بالكامل برمجياً عبر `python-pptx` مع انتقالات OOXML Morph حقيقية ومعاينات PNG بدقة `1920×1080`.
- **تنصيب بأمر واحد:** سكربتات تنصيب تلقائية لـ Windows PowerShell و macOS/Linux Bash تكتشف جميع المهارات الـ 24 وتنسخها لأي وكيل ذكاء اصطناعي.

---

## معرض المعاينة البصرية / Visual Preview Gallery

جميع الشرائح التالية مُولَّدة برمجياً من [`templates/Power_Skills_3D_Motion_Showcase.pptx`](templates/Power_Skills_3D_Motion_Showcase.pptx) بخط `Dubai` ودعم عربي `RTL` كامل مع انتقالات `p159:morph` أصلية بين الشرائح:

| الشريحة 01 — الغلاف الرئيسي / Hero Cover | الشريحة 04 — الموشن جرافيكس 3D البسيط / Simple 3D Motion |
| :---: | :---: |
| ![Hero Cover](docs/assets/slides/slide_01.png) | ![Simple 3D Motion Graphics](docs/assets/slides/slide_04.png) |
| **الشريحة 05 — مدار كاميرا 3D Morph (Keyframes A → B)** | **الشريحة 06 — البارالاكس ثلاثي الطبقات و Split-Crop** |
| ![3D Morph Camera Orbit](docs/assets/slides/slide_05.png) | ![Parallax and Split-Crop](docs/assets/slides/slide_06.png) |
| **الشريحة 08 — الزجاجية والنيومورفيزم وحلقة 270° KPI** | **الشريحة 11 — مخطط النجمة و DAX في Power BI** |
| ![Glassmorphism and 270 Donut](docs/assets/slides/slide_08.png) | ![Power BI Star Schema and DAX](docs/assets/slides/slide_11.png) |

> للاطلاع على الشرائح الـ 14 كاملة وشرح النتائج البصرية خطوة بخطوة: **[دليل الموشن جرافيكس ثلاثي الأبعاد والنتائج البصرية](docs/guides/3D_MOTION_GRAPHICS_AND_RESULTS.md)**.

---

## الأدلة المرجعية والقالب الجاهز / Flagship Guides & Showcase Deck

| المورد / Resource | الوصف / Description |
| :--- | :--- |
| **[قالب العرض التطبيقي (`.pptx`)](templates/Power_Skills_3D_Motion_Showcase.pptx)** | عرض تقديمي احترافي من 14 شريحة (`16:9`، عربي `RTL` + إنجليزي، انتقالات Morph أصلية) |
| **[دليل الموشن جرافيكس 3D وشرح النتائج](docs/guides/3D_MOTION_GRAPHICS_AND_RESULTS.md)** | شرح **3D موشن جرافيكس البسيط**، حركات 3D الخمس، Morph `!!`، والنتيجة البصرية لكل تقنية مع الصور |
| **[موسوعة أزرار الشريط الكاملة (`AR + EN`)](docs/guides/COMPLETE_RIBBON_BUTTONS_AR_EN.md)** | مرجع زرّاً بزر لـ PowerPoint و Power BI و Power Query مع 44+ اختصار لوحة مفاتيح |
| **[مصفوفة معمارية الـ 24 مهارة](docs/guides/SKILLS_ARCHITECTURE_MATRIX.md)** | ربط جميع المهارات الـ 24 بمسارات عمل متكاملة وجدول اختيار سريع للمهارة المناسبة |
| **[أبحاث التوثيق الرسمية (`docs/research/`)](docs/research/)** | [بيئة GitHub Skills](docs/research/github-skills-ecosystem.md) · [واجهة PowerPoint](docs/research/microsoft-powerpoint-ui-buttons.md) · [3D & Morph](docs/research/microsoft-powerpoint-3d-morph-motion.md) · [Power BI & DAX](docs/research/microsoft-powerbi-ui-dax-reference.md) |

---

## فهرس الـ 24 مهارة حسب المجال / Complete 24-Skill Catalog

### المجال 1: تصميم PowerPoint وإتقان الواجهة (`6 Skills`)
| # | المهارة / Skill | `SKILL.md` | المرجع المتخصص / Reference | أبرز ما تغطيه |
| :-: | :--- | :---: | :---: | :--- |
| **1** | `ppt-ribbon-buttons-and-shortcuts` | [SKILL.md](skills/ppt-ribbon-buttons-and-shortcuts/SKILL.md) | [Reference](skills/ppt-ribbon-buttons-and-shortcuts/references/ribbon-tabs-and-shortcuts.md) | جميع تبويبات الشريط (`AR+EN`)، الأجزاء الجانبية، و42+ اختصار |
| **2** | `ppt-slide-master-and-brand-themes` | [SKILL.md](skills/ppt-slide-master-and-brand-themes/SKILL.md) | [Reference](skills/ppt-slide-master-and-brand-themes/references/master-layouts-and-tokens.md) | الشريحة الرئيسية، الهويات اللونية، العناصر النائبة وإعادة التسمية |
| **3** | `ppt-consulting-slides-and-scqa` | [SKILL.md](skills/ppt-consulting-slides-and-scqa/SKILL.md) | [Reference](skills/ppt-consulting-slides-and-scqa/references/scqa-pyramid-action-titles.md) | أسلوب McKinsey `SCQA` والهرم، العناوين التنفيذية وتعتيم النقاط |
| **4** | `ppt-merge-shapes-and-image-masking` | [SKILL.md](skills/ppt-merge-shapes-and-image-masking/SKILL.md) | [Reference](skills/ppt-merge-shapes-and-image-masking/references/merge-shapes-and-masking-recipes.md) | أوامر `Merge Shapes` الخمسة، قناع النصوص وقص الصور المخصص |
| **5** | `ppt-glassmorphism-neumorphism-and-lighting` | [SKILL.md](skills/ppt-glassmorphism-neumorphism-and-lighting/SKILL.md) | [Reference](skills/ppt-glassmorphism-neumorphism-and-lighting/references/glass-neumorphism-and-shadows.md) | الزجاج الضبابي `Glassmorphism`، `Frosty Edge`، النيومورفيزم والإضاءة |
| **6** | `ppt-data-charts-and-infographics` | [SKILL.md](skills/ppt-data-charts-and-infographics/SKILL.md) | [Reference](skills/ppt-data-charts-and-infographics/references/charts-donuts-and-infographics.md) | الرسوم البيانية الاستشارية، عدّاد `270°` الدائري، والإنفوجرافيك السداسي |

### المجال 2: الموشن جرافيكس ثلاثي الأبعاد والحركات (`5 Skills`)
| # | المهارة / Skill | `SKILL.md` | المرجع / السكربت | أبرز ما تغطيه |
| :-: | :--- | :---: | :---: | :--- |
| **7** | `ppt-simple-3d-motion-graphics` | [SKILL.md](skills/ppt-simple-3d-motion-graphics/SKILL.md) | [Reference](skills/ppt-simple-3d-motion-graphics/references/native-3d-and-depth-tricks.md) | نماذج `.glb/.fbx`، حركات 3D الخمس، وتحويل 2D إلى 3D بدون Blender |
| **8** | `ppt-morph-transition-mastery` | [SKILL.md](skills/ppt-morph-transition-mastery/SKILL.md) | [Reference](skills/ppt-morph-transition-mastery/references/morph-rules-and-choreography.md) | قاعدة **`!!`** لمطابقة Morph، أوضاع الكائنات/الكلمات/الأحرف، وتدوير الكاميرا |
| **9** | `ppt-parallax-and-infinite-zoom` | [SKILL.md](skills/ppt-parallax-and-infinite-zoom/SKILL.md) | [Reference](skills/ppt-parallax-and-infinite-zoom/references/parallax-and-split-crop-recipes.md) | البارالاكس ثلاثي الطبقات، كشف العنوان بـ `Split-Crop` والتكبير اللانهائي |
| **10** | `ppt-motion-paths-and-looping-animations` | [SKILL.md](skills/ppt-motion-paths-and-looping-animations/SKILL.md) | [Reference](skills/ppt-motion-paths-and-looping-animations/references/timing-physics-and-chart-animations.md) | مسارات الحركة المرتدة، معادلات تأخير الشلال وحلقة `Audio Bookmark` |
| **11** | `ppt-3d-showcase-deck-generator` | [SKILL.md](skills/ppt-3d-showcase-deck-generator/SKILL.md) | [Ref](skills/ppt-3d-showcase-deck-generator/references/visual-results-explained.md) · [Script](skills/ppt-3d-showcase-deck-generator/scripts/generate_showcase_deck.py) | توليد عرض 14 شريحة عربي `RTL` مع `p159:morph` برمجياً |

### المجال 3: العروض التفاعلية والألعاب التعليمية (`3 Skills`)
| # | المهارة / Skill | `SKILL.md` | المرجع المتخصص / Reference | أبرز ما تغطيه |
| :-: | :--- | :---: | :---: | :--- |
| **12** | `ppt-slide-zoom-and-website-navigation` | [SKILL.md](skills/ppt-slide-zoom-and-website-navigation/SKILL.md) | [Reference](skills/ppt-slide-zoom-and-website-navigation/references/zoom-and-sidebar-ux.md) | قوائم `Zoom` بنمط Prezi، شريط جانبي قابل للطيّ، و`Hover Zoom` |
| **13** | `ppt-interactive-quizzes-and-assessment` | [SKILL.md](skills/ppt-interactive-quizzes-and-assessment/SKILL.md) | [Reference](skills/ppt-interactive-quizzes-and-assessment/references/triggers-and-assessment-systems.md) | اختبارات بـ Triggers، شرائح تغذية راجعة مخفية، ولوحات متصدرين |
| **14** | `ppt-spinning-wheel-and-3d-games` | [SKILL.md](skills/ppt-spinning-wheel-and-3d-games/SKILL.md) | [Reference](skills/ppt-spinning-wheel-and-3d-games/references/wheel-dice-and-cards.md) | عجلة الحظ الدوّارة، قائمة 8 شرائح، البطاقات المقلوبة والنرد ثلاثي الأبعاد |

### المجال 4: مسارات الذكاء الاصطناعي وأتمتة الكود (`2 Skills`)
| # | المهارة / Skill | `SKILL.md` | المرجع المتخصص / Reference | أبرز ما تغطيه |
| :-: | :--- | :---: | :---: | :--- |
| **15** | `ppt-ai-presentation-pipelines` | [SKILL.md](skills/ppt-ai-presentation-pipelines/SKILL.md) | [Reference](skills/ppt-ai-presentation-pipelines/references/ai-deck-workflows.md) | Gamma، Copilot، ChatGPT+ClassPoint، Claude HTML، Canva، Napkin AI |
| **16** | `ppt-python-ooxml-and-vba-automation` | [SKILL.md](skills/ppt-python-ooxml-and-vba-automation/SKILL.md) | [Reference](skills/ppt-python-ooxml-and-vba-automation/references/python-pptx-ooxml-vba.md) | `python-pptx`، حقن XML للـ Morph/3D، عربي `RTL` وماكرو VBA |

### المجال 5: Power BI و Power Query ولغة DAX (`4 Skills`)
| # | المهارة / Skill | `SKILL.md` | المرجع المتخصص / Reference | أبرز ما تغطيه |
| :-: | :--- | :---: | :---: | :--- |
| **17** | `pbi-power-query-etl-and-data-prep` | [SKILL.md](skills/pbi-power-query-etl-and-data-prep/SKILL.md) | [Reference](skills/pbi-power-query-etl-and-data-prep/references/power-query-etl-guide.md) | تنظيف البيانات، `Unpivot`، `Merge`/`Append`، `Split` و`Group By` |
| **18** | `pbi-star-schema-and-data-modeling` | [SKILL.md](skills/pbi-star-schema-and-data-modeling/SKILL.md) | [Reference](skills/pbi-star-schema-and-data-modeling/references/star-schema-and-tmdl-guide.md) | مخطط النجمة `1:*`، جدول التاريخ `DimDate`، `_Measures` و`PBIP/TMDL` |
| **19** | `pbi-dax-measures-and-time-intelligence` | [SKILL.md](skills/pbi-dax-measures-and-time-intelligence/SKILL.md) | [Reference](skills/pbi-dax-measures-and-time-intelligence/references/dax-cookbook-and-patterns.md) | `CALCULATE`، `SUMX`، `VAR/RETURN`، الذكاء الزمني، و`Field Parameters` |
| **20** | `pbi-modern-ux-bookmarks-and-ai-visuals` | [SKILL.md](skills/pbi-modern-ux-bookmarks-and-ai-visuals/SKILL.md) | [Reference](skills/pbi-modern-ux-bookmarks-and-ai-visuals/references/powerbi-ux-ribbon-and-ai.md) | واجهة `Liquid Glass`، الإشارات المرجعية، `Key Influencers` و`Decomposition Tree` |

### المجال 6: كتابة التقارير وورش العمل و Excel (`4 Skills`)
| # | المهارة / Skill | `SKILL.md` | المرجع المتخصص / Reference | أبرز ما تغطيه |
| :-: | :--- | :---: | :---: | :--- |
| **21** | `executive-and-academic-report-writing` | [SKILL.md](skills/executive-and-academic-report-writing/SKILL.md) | [Reference](skills/executive-and-academic-report-writing/references/report-frameworks-and-templates.md) | إطار الـ 7 خطوات، تدقيق `5C` (`IIA 2400`)، والتقارير التنفيذية والأكاديمية |
| **22** | `data-storytelling-and-workshop-facilitation` | [SKILL.md](skills/data-storytelling-and-workshop-facilitation/SKILL.md) | [Reference](skills/data-storytelling-and-workshop-facilitation/references/storytelling-and-workshops.md) | سرد البيانات من 3 خطوات، الورش المصغرة (15 دقيقة) وورش `OKR` |
| **23** | `excel-dashboards-pivots-and-slicers` | [SKILL.md](skills/excel-dashboards-pivots-and-slicers/SKILL.md) | [Reference](skills/excel-dashboards-pivots-and-slicers/references/excel-dashboards-and-charts.md) | `Pivot Tables`، `Slicers`، متعقب المهام `100%` ومخطط McKinsey الدائري |
| **24** | `excel-shortcuts-printing-macros-and-megastat` | [SKILL.md](skills/excel-shortcuts-printing-macros-and-megastat/SKILL.md) | [Reference](skills/excel-shortcuts-printing-macros-and-megastat/references/shortcuts-print-macros-megastat.md) | 15+ اختصار، الطباعة في صفحة واحدة، الماكرو بدون كود، و`MegaStat` |

---

## التنصيب السريع / Quick Installation

### 1) استنساخ المستودع / Clone
```bash
git clone https://github.com/hossam2003gad-lgtm/power-skills-hub.git
cd power-skills-hub
```

### 2) Windows PowerShell (`Antigravity` / `Claude Code` / `Codex`)
```powershell
# معاينة بدون تعديل (Dry-Run)
.\scripts\install-skills.ps1 -DryRun

# Antigravity (المسار الافتراضي: ~/.gemini/config/skills)
.\scripts\install-skills.ps1

# Claude Code (مع استبدال النسخ السابقة)
.\scripts\install-skills.ps1 -TargetDir "$HOME\.claude\skills" -Force

# Codex
.\scripts\install-skills.ps1 -TargetDir "$HOME\.codex\skills" -Force
```

### 3) macOS / Linux Bash
```bash
chmod +x ./scripts/install-skills.sh

# معاينة بدون تعديل (Dry-Run)
./scripts/install-skills.sh --dry-run

# Antigravity (default: ~/.gemini/config/skills)
./scripts/install-skills.sh

# Claude Code / Codex
./scripts/install-skills.sh --target "${HOME}/.claude/skills" --force
./scripts/install-skills.sh --target "${HOME}/.codex/skills" --force
```

---

## إعادة توليد العرض التطبيقي / Regenerate the Showcase PPTX

```bash
pip install python-pptx==1.0.2
python skills/ppt-3d-showcase-deck-generator/scripts/generate_showcase_deck.py
```

---

## الترخيص / License

هذا المشروع مرخّص بموجب رخصة **[MIT License](LICENSE)** © 2026.
