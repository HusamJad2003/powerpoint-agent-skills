# Morph Rules, Keyframe Choreography & OOXML Spec

Complete technical guide covering every core **Morph transition** mechanic and `[MS-PPTX]` OOXML implementation.

---

## 1. Point A → B → C Choreography Workflow

1. **Build Point B (Readable Hero State) First:** Final alignment, legible typography, clean margins.
2. **Duplicate Backward to Point A (`Ctrl + D`):** Move incoming elements off-canvas, shrink cards, or dim/hide secondary items (`Transparency = 100%`).
3. **Duplicate Forward to Point C (`Ctrl + D`):** Push Point B elements off-canvas on the opposite side and glide Point C content in.
4. **Apply `Transitions > Morph`** to **Point B** and **Point C** (`0.80–1.10 s`).

```mermaid
flowchart LR
  A["Slide A: Incoming Off-Canvas<br/>Hero Centered / Scaled"] -->|"Morph 0.90 s<br/>byObject"| B["Slide B: Final Readable Layout<br/>Action Title + Proof Visuals"]
  B -->|"Morph 0.90 s<br/>byObject"| C["Slide C: Old Exit Left<br/>Next Module Glides In Right"]
```

---

## 2. Staggered Off-Canvas Ladder (Natural Speed Variation)

Because Morph moves every element during the **same** transition duration, distance controls speed:
- Drag **Item 1** `4 cm` off the slide edge -> glides smoothly and slowly.
- Drag **Item 2** `10 cm` off the edge -> moves faster.
- Drag **Item 3** `18 cm` off the edge -> sweeps rapidly into lock!
- **Result:** Effortless, organic staggered arrival with zero manual delay bars in Animation Pane.

### Smooth Background Fade-In Trick
- Copy **Slide B's new background photo** onto **Slide A**, choose **`Send to Back`**, and set **Image Transparency = `100%`**. During Morph, the new scene gently cross-dissolves while foreground cards glide seamlessly.

---

## 3. Crop-Expand Photo Zoom (`Picture Format > Crop`)

- **EN:** `Picture Format > Crop` (`تنسيق الصورة > اقتصاص`)
- **Two distinct handle colors:**
  - **Black Handles (Crop Frame):** Control the visible mask window — expand to full 16:9 (`13.333" × 7.5"`) on Slide B.
  - **White Handles (Source Image):** Control zoom/pan of the underlying photograph *inside* the frame.
- **Editorial Dark Hero Overlay:** Set background photo to Black & White (`Format Picture > Picture Color`), then overlay a `#0B1220` rectangle at **`45%–60%` transparency** (`No Outline`).

---

## 4. Object Spotlight (Grayscale-to-Color Focus Morph)

1. Place a full **grayscale** team/product photo on the slide.
2. Duplicate the exact same photo directly on top in **full color**.
3. Crop the color copy (`Picture Format > Crop > Crop to Shape > Oval` or `Rectangle`) onto **Person / Item 1**.
4. Duplicate slide (`Ctrl + D`). On Slide 2, keep the **same** color photo object and move its crop window onto **Person / Item 2**.
5. Apply **`Transitions > Morph`** (`0.80–1.00 s`).
- **Rule:** Both the grayscale background AND the cropped color copy must exist on **both** slides so Morph interpolates the moving color lens cleanly.

---

## 5. Rotating Circular Carousel & Timeline Wheel

1. Start with a wide panoramic photo + optional dark overlay (`60%` opacity, `No Outline`).
2. Draw a center circle (2-stop Eyedropper gradient, `No Outline`) and an outer ring (`Circle: Hollow`, `No Fill`, gradient stroke).
3. Place 6 numbered nodes evenly around the outer ring (`Shift`-drag for exact `1:1` circles so rotation never wobbles). **Group (`Ctrl + G`) ring + nodes!**
4. *Background-Matched Cutout Variant:* `Circle: Hollow` + `Rectangle` -> `Shape Format > Merge Shapes > Subtract`. Fill the cutout wheel with **`Slide Background Fill`** and apply `Shadow > Center` (`30%` transparency, `40 pt` blur).
5. Duplicate Slide (`Ctrl + D`):
   - Rotate **outer ring** `90° Counterclockwise`.
   - Rotate **inner circle** `45° Clockwise` (counter-rotation feels engineered!).
   - Shift wide panoramic background left and scroll descriptions vertically.
6. Apply **`Transitions > Morph`** (`0.75–1.00 s`) across all stages.

---

## 6. Official `[MS-PPTX]` OOXML Morph Transition Snippet

Per Microsoft Open Specifications **`[MS-PPTX]`**:
- **Namespace:** `http://schemas.microsoft.com/office/powerpoint/2015/09/main` (`p159`)
- **Element:** `<p159:morph option="byObject|byWord|byChar"/>` (`CT_MorphTransition` / `ST_TransitionMorphOption`)
- **Wrapper:** Mandatory `<mc:AlternateContent>` with `<mc:Fallback><p:transition><p:fade/></p:transition></mc:Fallback>` for older PowerPoint builds.
- **Schema Child Order:** Insert **after** `<p:cSld>` and `<p:clrMapOvr>`, and **before** `<p:timing>`.

```python
from lxml import etree

P_NS = "http://schemas.openxmlformats.org/presentationml/2006/main"
MC_NS = "http://schemas.openxmlformats.org/markup-compatibility/2006"
P14_NS = "http://schemas.microsoft.com/office/powerpoint/2010/main"
P159_NS = "http://schemas.microsoft.com/office/powerpoint/2015/09/main"

def inject_morph(slide, option: str = "byObject", duration_ms: int = 900) -> None:
    sld = slide._element
    for child in list(sld):
        if child.tag == f"{{{P_NS}}}transition":
            sld.remove(child)
        elif child.tag == f"{{{MC_NS}}}AlternateContent" and child.find(f".//{{{P159_NS}}}morph") is not None:
            sld.remove(child)

    spd = "fast" if duration_ms <= 600 else ("med" if duration_ms <= 1200 else "slow")
    xml = f"""
    <mc:AlternateContent xmlns:mc="{MC_NS}" xmlns:p="{P_NS}" xmlns:p159="{P159_NS}">
      <mc:Choice Requires="p159">
        <p:transition spd="{spd}" p14:dur="{duration_ms}" xmlns:p14="{P14_NS}">
          <p159:morph option="{option}"/>
        </p:transition>
      </mc:Choice>
      <mc:Fallback>
        <p:transition spd="{spd}"><p:fade/></p:transition>
      </mc:Fallback>
    </mc:AlternateContent>
    """.strip()
    ac_el = etree.fromstring(xml)
    clr = sld.find(f"{{{P_NS}}}clrMapOvr")
    idx = (list(sld).index(clr) + 1) if clr is not None else len(sld)
    sld.insert(idx, ac_el)
```
