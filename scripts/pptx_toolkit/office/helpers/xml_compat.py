"""Cross-platform safe XML parsing compatibility layer.

Uses defusedxml when installed, and safely falls back to Python's stdlib
xml.dom.minidom / xml.etree.ElementTree while rejecting <!DOCTYPE and <!ENTITY
declarations before parsing (preventing XXE and entity-expansion attacks).
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import IO, Any

try:
    import defusedxml.ElementTree as _defused_et
    import defusedxml.minidom as _defused_minidom
    from defusedxml.common import DefusedXmlException as DefusedXmlException

    HAS_DEFUSEDXML = True
except ImportError:
    import xml.dom.minidom as _stdlib_minidom
    import xml.etree.ElementTree as _stdlib_et

    _defused_et = None
    _defused_minidom = None
    HAS_DEFUSEDXML = False

    class DefusedXmlException(Exception):  # type: ignore[no-redef]
        """Raised when unsafe XML constructs (DOCTYPE/ENTITY) are detected."""


_FORBIDDEN_XML_DECL_RE = re.compile(rb"<!\s*(DOCTYPE|ENTITY)\b", re.IGNORECASE)
_FORBIDDEN_TEXT_DECL_RE = re.compile(r"<!\s*(DOCTYPE|ENTITY)\b", re.IGNORECASE)


def _decode_for_scan(data: bytes) -> bytes:
    """Normalize UTF-16/UTF-32 BOM-encoded payloads so ASCII regex guards work."""
    if data.startswith((b"\xff\xfe\x00\x00", b"\x00\x00\xfe\xff")):
        try:
            return data.decode("utf-32").encode("utf-8", errors="ignore")
        except UnicodeDecodeError:
            return data
    if data.startswith((b"\xff\xfe", b"\xfe\xff")):
        try:
            return data.decode("utf-16").encode("utf-8", errors="ignore")
        except UnicodeDecodeError:
            return data
    return data


def _reject_unsafe_bytes(data: bytes, source: str = "<bytes>") -> None:
    if _FORBIDDEN_XML_DECL_RE.search(_decode_for_scan(data)):
        raise DefusedXmlException(
            f"Unsafe XML declaration (DOCTYPE/ENTITY) blocked in {source}"
        )


def _reject_unsafe_text(text: str, source: str = "<string>") -> None:
    if _FORBIDDEN_TEXT_DECL_RE.search(text):
        raise DefusedXmlException(
            f"Unsafe XML declaration (DOCTYPE/ENTITY) blocked in {source}"
        )


def parse_minidom(path_or_file: str | Path | IO[bytes]):
    """Safely parse an XML file into a DOM Document."""
    if HAS_DEFUSEDXML:
        if isinstance(path_or_file, (str, Path)):
            return _defused_minidom.parse(str(path_or_file))
        return _defused_minidom.parse(path_or_file)

    if isinstance(path_or_file, (str, Path)):
        raw = Path(path_or_file).read_bytes()
        _reject_unsafe_bytes(raw, str(path_or_file))
        return _stdlib_minidom.parseString(raw)

    raw = path_or_file.read()
    if isinstance(raw, str):
        _reject_unsafe_text(raw)
        return _stdlib_minidom.parseString(raw)
    _reject_unsafe_bytes(raw)
    return _stdlib_minidom.parseString(raw)


def parse_minidom_string(data: str | bytes):
    """Safely parse an XML string or bytes into a DOM Document."""
    if HAS_DEFUSEDXML:
        return _defused_minidom.parseString(data)

    if isinstance(data, bytes):
        _reject_unsafe_bytes(data)
    else:
        _reject_unsafe_text(data)
    return _stdlib_minidom.parseString(data)


def et_fromstring(data: str | bytes):
    """Safely parse an XML string or bytes into an ElementTree Element."""
    if HAS_DEFUSEDXML:
        return _defused_et.fromstring(data)

    if isinstance(data, bytes):
        _reject_unsafe_bytes(data)
    else:
        _reject_unsafe_text(data)
    return _stdlib_et.fromstring(data)


def et_parse(path_or_file: str | Path | IO[bytes]):
    """Safely parse an XML file into an ElementTree."""
    if HAS_DEFUSEDXML:
        return _defused_et.parse(
            str(path_or_file) if isinstance(path_or_file, Path) else path_or_file
        )

    import io

    if isinstance(path_or_file, (str, Path)):
        raw = Path(path_or_file).read_bytes()
        _reject_unsafe_bytes(raw, str(path_or_file))
        return _stdlib_et.ElementTree(_stdlib_et.fromstring(raw))

    raw = path_or_file.read()
    if isinstance(raw, str):
        _reject_unsafe_text(raw)
        return _stdlib_et.parse(io.StringIO(raw))
    _reject_unsafe_bytes(raw)
    return _stdlib_et.ElementTree(_stdlib_et.fromstring(raw))


def et_iterparse(source: str | Path | IO[bytes], events: tuple[str, ...] = ("end",)):
    """Safely iterparse XML after checking raw bytes for DOCTYPE/ENTITY."""
    if HAS_DEFUSEDXML:
        return _defused_et.iterparse(
            str(source) if isinstance(source, Path) else source, events=events
        )

    import io

    if isinstance(source, (str, Path)):
        raw = Path(source).read_bytes()
        _reject_unsafe_bytes(raw, str(source))
        return _stdlib_et.iterparse(io.BytesIO(raw), events=events)

    raw = source.read()
    if isinstance(raw, str):
        _reject_unsafe_text(raw)
        return _stdlib_et.iterparse(io.StringIO(raw), events=events)
    _reject_unsafe_bytes(raw)
    return _stdlib_et.iterparse(io.BytesIO(raw), events=events)


def et_tostring(elem: Any, encoding: str | None = "utf-8") -> bytes | str:
    """Serialize an ElementTree element using the active backend."""
    if HAS_DEFUSEDXML:
        return _defused_et.tostring(elem, encoding=encoding)
    return _stdlib_et.tostring(elem, encoding=encoding)


ETParseError = _defused_et.ParseError if HAS_DEFUSEDXML else _stdlib_et.ParseError
