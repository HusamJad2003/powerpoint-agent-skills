"""RTL typography, Arabic shaping, and Morph transition safety checks for PowerPoint slides.

Errors (fatal):
  - Slide contains cursive RTL characters (Arabic/Persian/Urdu U+0600-U+06FF,
    U+0750-U+077F, U+08A0-U+08FF) AND uses <p159:morph option="byChar"/>.
  - Slide text contains Arabic Presentation Forms (U+FB50-U+FDFF, U+FE70-U+FEFF),
    indicating reversed/pre-shaped Arabic text hacks instead of logical Unicode.

Warnings (non-fatal unless --strict):
  - <p159:morph> inside <mc:AlternateContent> without <mc:Fallback><p:fade/></mc:Fallback>.
  - Paragraph (<a:p>) with >= 50% RTL alphabetic characters missing rtl="1" on <a:pPr>
    or missing <a:cs> complex-script font binding.
"""

from __future__ import annotations

import argparse
import re
import sys
import zipfile
from pathlib import Path
from typing import Mapping

try:
    from .xml_compat import DefusedXmlException, ETParseError, et_fromstring
except ImportError:
    # Standalone script execution fallback
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from xml_compat import DefusedXmlException, ETParseError, et_fromstring

_CURSIVE_RTL_RE = re.compile(r"[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF]")
_ANY_RTL_RE = re.compile(r"[\u0590-\u05FF\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF]")
_ARABIC_PRES_FORMS_RE = re.compile(r"[\uFB50-\uFDFF\uFE70-\uFEFF]")
_SLIDE_PART_RE = re.compile(r"^ppt/slides/slide\d+\.xml$")


def _local(tag: str) -> str:
    return tag.rsplit("}", 1)[-1] if "}" in tag else tag


def _is_rtl_char(ch: str) -> bool:
    return bool(_ANY_RTL_RE.match(ch))


def _has_morph_fade_fallback(root) -> tuple[bool, list[str]]:
    """Return (has_morph, warnings_for_missing_fallback)."""
    warnings: list[str] = []
    has_any_morph = False

    # Build set of <mc:AlternateContent> nodes that contain a <p159:morph> and check Fallback
    alt_checked: set[int] = set()
    for elem in root.iter():
        if _local(elem.tag) == "AlternateContent":
            choices = [c for c in elem if _local(c.tag) == "Choice"]
            fallbacks = [c for c in elem if _local(c.tag) == "Fallback"]
            choice_has_morph = any(
                _local(sub.tag) == "morph"
                for ch in choices
                for sub in ch.iter()
            )
            if not choice_has_morph:
                continue
            has_any_morph = True
            for ch in choices:
                for sub in ch.iter():
                    if _local(sub.tag) == "morph":
                        alt_checked.add(id(sub))
            fallback_has_fade = any(
                _local(sub.tag) == "fade"
                for fb in fallbacks
                for sub in fb.iter()
            )
            if not fallback_has_fade:
                warnings.append(
                    "<p159:morph> transition lacks <mc:Fallback><p:transition><p:fade/></p:transition></mc:Fallback> "
                    "for legacy PowerPoint versions"
                )

    # Catch bare <p159:morph> outside <mc:AlternateContent>
    for elem in root.iter():
        if _local(elem.tag) == "morph" and id(elem) not in alt_checked:
            has_any_morph = True
            warnings.append(
                "<p159:morph> is not wrapped in <mc:AlternateContent> with a "
                "<mc:Fallback><p:fade/></mc:Fallback> transition"
            )

    return has_any_morph, warnings


def _extract_paragraph_text(p_elem) -> str:
    parts: list[str] = []
    for sub in p_elem.iter():
        if _local(sub.tag) == "t" and sub.text:
            parts.append(sub.text)
    return "".join(parts)


def check_rtl_and_morph_part(part: str, xml_bytes: bytes) -> tuple[list[str], list[str]]:
    """Inspect a single slide XML payload and return (errors, warnings)."""
    errors: list[str] = []
    warnings: list[str] = []

    try:
        root = et_fromstring(xml_bytes)
    except (ETParseError, DefusedXmlException, ValueError) as exc:
        return [f"{part}: XML parse error during RTL/Morph check: {exc}"], []

    all_text_parts = [
        e.text for e in root.iter() if _local(e.tag) == "t" and e.text
    ]
    full_text = "".join(all_text_parts)

    has_cursive_rtl = bool(_CURSIVE_RTL_RE.search(full_text))
    has_pres_forms = bool(_ARABIC_PRES_FORMS_RE.search(full_text))

    # ERROR 1: Cursive RTL text + <p159:morph option="byChar"/>
    by_char_morph = any(
        _local(e.tag) == "morph" and e.get("option", "").strip().lower() == "bychar"
        for e in root.iter()
    )
    if has_cursive_rtl and by_char_morph:
        errors.append(
            f'{part}: slide contains cursive RTL text (Arabic/Persian/Urdu U+0600-U+06FF) '
            f'AND <p159:morph option="byChar"/>, which shatters connected glyphs. '
            f'Fix: change option="byChar" to option="byObject" or option="byWord".'
        )

    # ERROR 2: Arabic Presentation Forms (reversed/pre-shaped hack)
    if has_pres_forms:
        samples = sorted(set(_ARABIC_PRES_FORMS_RE.findall(full_text)))[:6]
        codes = ", ".join(f"U+{ord(c):04X}" for c in samples)
        errors.append(
            f"{part}: slide contains Arabic Presentation Forms ({codes}), suggesting "
            f"pre-shaped or reversed Arabic text hacks. Fix: replace with logical Unicode "
            f'Arabic (U+0600-U+06FF) with <a:pPr rtl="1" algn="r"/> and <a:cs typeface="..."/>.'
        )

    # WARNING 1: <p159:morph> missing <mc:Fallback><p:fade/></mc:Fallback>
    _, morph_warnings = _has_morph_fade_fallback(root)
    for w in morph_warnings:
        warnings.append(f"{part}: {w}")

    # WARNING 2: RTL-dominant paragraphs missing rtl="1" or <a:cs> font binding
    missing_rtl_attr = 0
    missing_cs_font = 0
    for elem in root.iter():
        if _local(elem.tag) != "p":
            continue
        p_text = _extract_paragraph_text(elem)
        alpha_chars = [ch for ch in p_text if ch.isalpha()]
        if not alpha_chars:
            continue
        rtl_count = sum(1 for ch in alpha_chars if _is_rtl_char(ch))
        if rtl_count / len(alpha_chars) < 0.5:
            continue

        p_pr = next((c for c in elem if _local(c.tag) == "pPr"), None)
        rtl_val = (p_pr.get("rtl", "") if p_pr is not None else "").strip().lower()
        if rtl_val not in ("1", "true"):
            missing_rtl_attr += 1

        has_cs = any(_local(sub.tag) == "cs" for sub in elem.iter())
        if not has_cs:
            missing_cs_font += 1

    if missing_rtl_attr:
        warnings.append(
            f"{part}: {missing_rtl_attr} RTL-dominant paragraph(s) (>=50% RTL chars) "
            f'missing rtl="1" on <a:pPr>. Fix: add rtl="1" (and algn="r" if right-aligned).'
        )
    if missing_cs_font:
        warnings.append(
            f"{part}: {missing_cs_font} RTL-dominant paragraph(s) (>=50% RTL chars) "
            f"missing <a:cs> complex-script font binding. Fix: add <a:cs typeface=\"...\"/> "
            f"in <a:rPr> or <a:defRPr>."
        )

    return errors, warnings


def find_rtl_morph_issues(files: Mapping[str, bytes]) -> tuple[list[str], list[str]]:
    """Run RTL/Morph safety checks across all slide XML parts in a package map."""
    all_errors: list[str] = []
    all_warnings: list[str] = []
    for part in sorted(n for n in files if _SLIDE_PART_RE.fullmatch(n)):
        errs, warns = check_rtl_and_morph_part(part, files[part])
        all_errors.extend(errs)
        all_warnings.extend(warns)
    return all_errors, all_warnings


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Check PowerPoint slides for Arabic/RTL Morph and shaping hazards."
    )
    parser.add_argument("path", help="Path to a .pptx/.potx/.pptm/.ppsx file or slide XML")
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Treat RTL/Morph warnings as fatal errors (non-zero exit).",
    )
    args = parser.parse_args()

    target = Path(args.path)
    if not target.is_file():
        sys.exit(f"Error: file not found: {target}")

    if target.suffix.lower() == ".xml":
        errors, warnings = check_rtl_and_morph_part(target.name, target.read_bytes())
    elif zipfile.is_zipfile(target):
        with zipfile.ZipFile(target, "r") as zf:
            files = {
                name: zf.read(name)
                for name in zf.namelist()
                if _SLIDE_PART_RE.fullmatch(name)
            }
        errors, warnings = find_rtl_morph_issues(files)
    else:
        sys.exit(f"Error: {target} is neither an XML file nor a ZIP/PPTX archive")

    for w in warnings:
        print(f"WARNING - {w}")
    for e in errors:
        print(f"ERROR - {e}")

    if errors or (args.strict and warnings):
        sys.exit(1)
    print(f"OK - 0 errors, {len(warnings)} warning(s)")


if __name__ == "__main__":
    main()
