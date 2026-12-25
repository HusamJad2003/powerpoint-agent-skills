"""Validate PowerPoint OOXML packages against ISO/IEC 29500-4:2016 XSD schemas and RTL/Morph rules.

Usage:
    python scripts/pptx_toolkit/office/validate.py deck.pptx [--original src.pptx] [-v] [--auto-repair] [--strict]
"""

from __future__ import annotations

import argparse
import sys
import tempfile
import zipfile
from pathlib import Path

_OFFICE_DIR = Path(__file__).resolve().parent
_TOOLKIT_DIR = _OFFICE_DIR.parent
for _p in (str(_OFFICE_DIR), str(_TOOLKIT_DIR)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from helpers import OOXML_FAMILY, folder_entries, rezip, safe_extract  # noqa: E402
from validators import PPTXSchemaValidator  # noqa: E402


def _count(folders: list[str]) -> str:
    return "1 folder entry" if len(folders) == 1 else f"{len(folders)} folder entries"


def _fail(message: str):
    print(f"Error: {message}", file=sys.stderr)
    sys.exit(2)


def _unpack(package: Path, dest: Path):
    try:
        with zipfile.ZipFile(package, "r") as zf:
            safe_extract(zf, dest)
    except Exception as e:
        _fail(f"cannot unpack {package}: {e}")


def main():
    parser = argparse.ArgumentParser(
        description="Validate PowerPoint OOXML files against XSD schemas, chart/slide rules, and RTL/Morph safety."
    )
    parser.add_argument(
        "path",
        help="Path to unpacked directory or packed PowerPoint file (.pptx/.potx/.pptm/.ppsx)",
    )
    parser.add_argument(
        "--original",
        required=False,
        default=None,
        help="Path to original template file to baseline XSD and slide checks.",
    )
    parser.add_argument(
        "-v",
        "--verbose",
        action="store_true",
        help="Enable verbose output",
    )
    parser.add_argument(
        "--auto-repair",
        action="store_true",
        help="Repair missing xml:space='preserve' and strip ZIP folder entries in place.",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Treat RTL/Morph and Anti-Template warnings as errors.",
    )
    parser.add_argument(
        "--allow-edit-existing",
        action="store_true",
        help="Skip Gate 5 template-cloning check (only when editing user-supplied existing decks).",
    )
    parser.add_argument(
        "--blueprint",
        required=False,
        default=None,
        help="Optional blueprint.json for Gate 6 Blueprint-to-XML reality check and morph_group_id.",
    )
    args = parser.parse_args()

    path = Path(args.path)
    if not path.exists():
        _fail(f"{path} does not exist")

    original_file = None
    if args.original:
        original_file = Path(args.original)
        if not original_file.is_file():
            _fail(f"{original_file} is not a file")
        if original_file.suffix.lower() not in OOXML_FAMILY:
            _fail(
                f"{original_file} must be one of: {', '.join(sorted(OOXML_FAMILY))}"
            )
        with tempfile.TemporaryDirectory() as scratch:
            _unpack(original_file, Path(scratch))

    family = OOXML_FAMILY.get((original_file or path).suffix.lower())
    if family is None:
        if path.is_dir():
            family = "pptx"
        else:
            _fail(
                f"Cannot determine file type from {path}. Use --original or provide one of: "
                ".pptx, .potx, .pptm, .ppsx"
            )

    if family != "pptx":
        _fail(
            f"scripts/pptx_toolkit/office/validate.py validates PowerPoint packages (.pptx/.potx/.pptm/.ppsx), not {family}."
        )

    packed_file = None
    temp_dir_ctx = None
    if path.is_file() and path.suffix.lower() in OOXML_FAMILY:
        packed_file = path
        temp_dir_ctx = tempfile.TemporaryDirectory()
        unpacked_dir = Path(temp_dir_ctx.name)
        _unpack(path, unpacked_dir)
    else:
        if not path.is_dir():
            _fail(f"{path} is not a directory or PowerPoint file")
        unpacked_dir = path

    validator = PPTXSchemaValidator(
        unpacked_dir,
        original_file,
        verbose=args.verbose,
        strict_rtl_morph=args.strict,
        allow_edit_existing=args.allow_edit_existing or (original_file is not None),
        blueprint_path=Path(args.blueprint) if args.blueprint else None,
    )

    folders = folder_entries(packed_file) if packed_file is not None else []
    unsaved_repairs = 0

    if args.auto_repair:
        total_repairs = validator.repair()
        if total_repairs:
            print(f"Auto-repaired {total_repairs} issue(s)")
        if packed_file is not None and (total_repairs or folders):
            try:
                rezip(unpacked_dir, packed_file)
            except OSError as e:
                unsaved_repairs = total_repairs
                print(
                    f"Could not write {packed_file} ({e.strerror or e}); "
                    "run --auto-repair on a writable copy."
                )
            else:
                if folders:
                    print(f"Removed {_count(folders)} from the ZIP")
                print(f"Wrote repaired file to {packed_file}")
    elif folders:
        print(
            f"Note: {_count(folders)} in the ZIP. Cloud co-editing services may reject them. "
            "Repack cleanly with: python scripts/pptx_toolkit/pack.py <unpacked_dir> <out.pptx> "
            "(or pass --auto-repair)."
        )

    success = validator.validate()

    if unsaved_repairs:
        print(
            f"FAILED - {packed_file} was not rewritten and still has {unsaved_repairs} unsaved repair(s)"
        )
        success = False

    if temp_dir_ctx is not None:
        temp_dir_ctx.cleanup()

    if success:
        print("All validations PASSED!")

    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
