"""Cross-platform LibreOffice (soffice) wrapper + Windows PowerPoint COM fallback.

Features:
  - Auto-discovers soffice on PATH or C:\\Program Files\\LibreOffice\\program\\soffice.exe
    (and Program Files (x86)).
  - Strips non-http/mailto external .rels links before headless conversion.
  - On Linux sandboxes where AF_UNIX sockets are blocked, applies an LD_PRELOAD shim.
  - On Windows when LibreOffice is absent, provides export_with_powerpoint_com()
    using PowerShell + PowerPoint.Application COM inside try/finally (zero orphaned POWERPNT.EXE).
"""

from __future__ import annotations

import contextlib
import os
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import zipfile
from collections.abc import Iterable
from pathlib import Path

try:
    from .helpers.xml_compat import ETParseError, et_fromstring, et_tostring
except ImportError:
    _OFFICE_DIR = Path(__file__).resolve().parent
    if str(_OFFICE_DIR) not in sys.path:
        sys.path.insert(0, str(_OFFICE_DIR))
    from helpers.xml_compat import ETParseError, et_fromstring, et_tostring


_WIN_SOFFICE_CANDIDATES = (
    Path(r"C:\Program Files\LibreOffice\program\soffice.exe"),
    Path(r"C:\Program Files (x86)\LibreOffice\program\soffice.exe"),
)

_SHIM_SO = Path(tempfile.gettempdir()) / "lo_socket_shim.so"

_DRAWN_FORMATS = frozenset(
    {
        "pdf",
        "png",
        "jpg",
        "jpeg",
        "gif",
        "bmp",
        "tif",
        "tiff",
        "webp",
        "svg",
        "eps",
        "emf",
        "wmf",
    }
)
_WEB_OR_MAIL = re.compile(r"^(?:https?|mailto):", re.I)
_RELS_NS = "http://schemas.openxmlformats.org/package/2006/relationships"
_NO_RELS = f'<Relationships xmlns="{_RELS_NS}"/>'.encode()
_MAX_RELS_BYTES = 32 * 1024 * 1024


def find_soffice() -> str | None:
    """Locate soffice executable on PATH or standard Windows install folders."""
    on_path = shutil.which("soffice") or shutil.which("libreoffice")
    if on_path:
        return on_path
    if os.name == "nt":
        for candidate in _WIN_SOFFICE_CANDIDATES:
            if candidate.is_file():
                return str(candidate)
    return None


def get_soffice_env() -> dict[str, str]:
    env = os.environ.copy()
    env["SAL_USE_VCLPLUGIN"] = "svp"
    if os.name != "nt" and _needs_shim():
        shim = _ensure_shim()
        env["LD_PRELOAD"] = str(shim)
    return env


def run_soffice(args: Iterable[str], **kwargs) -> subprocess.CompletedProcess:
    exe = find_soffice()
    if not exe:
        raise FileNotFoundError(
            "LibreOffice (soffice) was not found on PATH or standard Program Files paths."
        )
    args_list = list(args)
    with contextlib.ExitStack() as stack:
        if not any(str(a).startswith("-env:UserInstallation") for a in args_list):
            profile = stack.enter_context(
                tempfile.TemporaryDirectory(
                    prefix="lo_profile_", ignore_cleanup_errors=True
                )
            )
            args_list = [f"-env:UserInstallation={Path(profile).as_uri()}"] + args_list
        if _draws_the_document(args_list):
            copies = Path(
                stack.enter_context(
                    tempfile.TemporaryDirectory(
                        prefix="lo_input_", ignore_cleanup_errors=True
                    )
                )
            )
            args_list = [
                _without_outside_links(str(a), copies / str(i))
                for i, a in enumerate(args_list)
            ]
        return subprocess.run(
            [exe] + args_list, env=get_soffice_env(), **kwargs
        )


def export_with_powerpoint_com(
    pptx_path: Path, out_dir: Path, fmt: str = "png", width: int = 1280, height: int = 720
) -> list[Path]:
    """Windows-only fallback: export slides to PNG or PDF via Microsoft PowerPoint COM.

    Uses PowerShell with strict try/finally cleanup so POWERPNT.EXE never leaks.
    """
    if os.name != "nt":
        raise RuntimeError("PowerPoint COM fallback is only available on Windows.")

    pptx_path = Path(pptx_path).resolve()
    out_dir = Path(out_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    fmt_lower = fmt.lower()

    if fmt_lower == "pdf":
        target = out_dir / f"{pptx_path.stem}.pdf"
        ps_script = f"""
$ErrorActionPreference = 'Stop'
$ppt = $null
$pres = $null
try {{
    $ppt = New-Object -ComObject PowerPoint.Application
    $pres = $ppt.Presentations.Open('{str(pptx_path).replace("'", "''")}', $true, $false, $false)
    # 32 = ppSaveAsPDF
    $pres.SaveAs('{str(target).replace("'", "''")}', 32)
}} finally {{
    if ($null -ne $pres) {{
        $pres.Close()
        [System.Runtime.InteropServices.Marshal]::ReleaseComObject($pres) | Out-Null
    }}
    if ($null -ne $ppt) {{
        $ppt.Quit()
        [System.Runtime.InteropServices.Marshal]::ReleaseComObject($ppt) | Out-Null
    }}
    [GC]::Collect()
    [GC]::WaitForPendingFinalizers()
}}
"""
    elif fmt_lower == "png":
        ps_script = f"""
$ErrorActionPreference = 'Stop'
$ppt = $null
$pres = $null
try {{
    $ppt = New-Object -ComObject PowerPoint.Application
    $pres = $ppt.Presentations.Open('{str(pptx_path).replace("'", "''")}', $true, $false, $false)
    $i = 1
    foreach ($slide in $pres.Slides) {{
        $name = ('slide-{{0:D3}}.png' -f $i)
        $dest = Join-Path '{str(out_dir).replace("'", "''")}' $name
        $slide.Export($dest, 'PNG', {int(width)}, {int(height)})
        $i++
    }}
}} finally {{
    if ($null -ne $pres) {{
        $pres.Close()
        [System.Runtime.InteropServices.Marshal]::ReleaseComObject($pres) | Out-Null
    }}
    if ($null -ne $ppt) {{
        $ppt.Quit()
        [System.Runtime.InteropServices.Marshal]::ReleaseComObject($ppt) | Out-Null
    }}
    [GC]::Collect()
    [GC]::WaitForPendingFinalizers()
}}
"""
    else:
        raise ValueError(f"Unsupported PowerPoint COM export format: {fmt!r}")

    proc = subprocess.run(
        ["powershell", "-NoProfile", "-NonInteractive", "-Command", ps_script],
        capture_output=True,
        text=True,
    )
    if proc.returncode != 0:
        detail = (proc.stderr or proc.stdout or "").strip()
        raise RuntimeError(f"PowerPoint COM export failed: {detail}")

    if fmt_lower == "pdf":
        target = out_dir / f"{pptx_path.stem}.pdf"
        return [target] if target.is_file() else []
    return sorted(out_dir.glob("slide-*.png"))


def _draws_the_document(args: list) -> bool:
    for flag, value in zip(args, args[1:]):
        if str(flag) in ("--convert-to", "-convert-to"):
            return str(value).split(":")[0].lower() in _DRAWN_FORMATS
    return False


def _cut_outside_links(rels: bytes) -> bytes | None:
    try:
        root = et_fromstring(rels)
    except (ETParseError, ValueError, LookupError):
        return _NO_RELS
    cut = False
    for entry in root.iter():
        if entry.get("TargetMode", "Internal") == "Internal":
            continue
        if _WEB_OR_MAIL.match(entry.get("Target", "")):
            continue
        entry.set("TargetMode", "External")
        entry.set("Target", "about:blank")
        cut = True
    if not cut:
        return None
    for element in root.iter():
        element.tag = element.tag.rsplit("}", 1)[-1]
    root.set("xmlns", _RELS_NS)
    data = et_tostring(root)
    return data if isinstance(data, bytes) else data.encode("utf-8")


def _without_outside_links(arg: str, folder: Path) -> str:
    if not os.path.isfile(arg) or not zipfile.is_zipfile(arg):
        return arg
    with open(arg, "rb") as file:
        if file.read(4) != b"PK\x03\x04":
            return arg
    with zipfile.ZipFile(arg) as package:
        cut = {}
        for member in package.infolist():
            if member.filename.lower().endswith(".rels"):
                try:
                    data = (
                        package.read(member)
                        if member.file_size <= _MAX_RELS_BYTES
                        else None
                    )
                except Exception:
                    data = None
                rels = _NO_RELS if data is None else _cut_outside_links(data)
                if rels is not None:
                    cut[member.filename] = rels
        if not cut:
            return arg
        folder.mkdir()
        copy = folder / Path(arg).name
        with zipfile.ZipFile(copy, "w") as out:
            for member in package.infolist():
                entry = zipfile.ZipInfo(member.filename, member.date_time)
                entry.compress_type = member.compress_type
                if member.filename in cut:
                    entry.compress_type = zipfile.ZIP_DEFLATED
                    out.writestr(entry, cut[member.filename])
                else:
                    with (
                        package.open(member) as source,
                        out.open(entry, "w", force_zip64=True) as target,
                    ):
                        shutil.copyfileobj(source, target)
    return str(copy)


def _needs_shim() -> bool:
    if not hasattr(socket, "AF_UNIX"):
        return False
    try:
        s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        s.close()
        return False
    except OSError:
        return True


def _ensure_shim() -> Path:
    if _SHIM_SO.exists():
        return _SHIM_SO

    src = Path(tempfile.gettempdir()) / "lo_socket_shim.c"
    src.write_text(_SHIM_SOURCE, encoding="utf-8")
    subprocess.run(
        ["gcc", "-shared", "-fPIC", "-o", str(_SHIM_SO), str(src), "-ldl"],
        check=True,
        capture_output=True,
    )
    src.unlink()
    return _SHIM_SO


_SHIM_SOURCE = r"""
#define _GNU_SOURCE
#include <dlfcn.h>
#include <errno.h>
#include <signal.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/socket.h>
#include <unistd.h>

static int (*real_socket)(int, int, int);
static int (*real_socketpair)(int, int, int, int[2]);
static int (*real_listen)(int, int);
static int (*real_accept)(int, struct sockaddr *, socklen_t *);
static int (*real_close)(int);
static int (*real_read)(int, void *, size_t);

static int is_shimmed[1024];
static int peer_of[1024];
static int wake_r[1024];
static int wake_w[1024];
static int listener_fd = -1;

__attribute__((constructor))
static void init(void) {
    real_socket     = dlsym(RTLD_NEXT, "socket");
    real_socketpair = dlsym(RTLD_NEXT, "socketpair");
    real_listen     = dlsym(RTLD_NEXT, "listen");
    real_accept     = dlsym(RTLD_NEXT, "accept");
    real_close      = dlsym(RTLD_NEXT, "close");
    real_read       = dlsym(RTLD_NEXT, "read");
    for (int i = 0; i < 1024; i++) {
        peer_of[i] = -1;
        wake_r[i]  = -1;
        wake_w[i]  = -1;
    }
}

int socket(int domain, int type, int protocol) {
    if (domain == AF_UNIX) {
        int fd = real_socket(domain, type, protocol);
        if (fd >= 0) return fd;
        int sv[2];
        if (real_socketpair(domain, type, protocol, sv) == 0) {
            if (sv[0] >= 0 && sv[0] < 1024) {
                is_shimmed[sv[0]] = 1;
                peer_of[sv[0]]    = sv[1];
                int wp[2];
                if (pipe(wp) == 0) {
                    wake_r[sv[0]] = wp[0];
                    wake_w[sv[0]] = wp[1];
                }
            }
            return sv[0];
        }
        errno = EPERM;
        return -1;
    }
    return real_socket(domain, type, protocol);
}

int listen(int sockfd, int backlog) {
    if (sockfd >= 0 && sockfd < 1024 && is_shimmed[sockfd]) {
        listener_fd = sockfd;
        return 0;
    }
    return real_listen(sockfd, backlog);
}

int accept(int sockfd, struct sockaddr *addr, socklen_t *addrlen) {
    if (sockfd >= 0 && sockfd < 1024 && is_shimmed[sockfd]) {
        if (wake_r[sockfd] >= 0) {
            char buf;
            real_read(wake_r[sockfd], &buf, 1);
        }
        errno = ECONNABORTED;
        return -1;
    }
    return real_accept(sockfd, addr, addrlen);
}

int close(int fd) {
    if (fd >= 0 && fd < 1024 && is_shimmed[fd]) {
        int was_listener = (fd == listener_fd);
        is_shimmed[fd] = 0;

        if (wake_w[fd] >= 0) {
            char c = 0;
            write(wake_w[fd], &c, 1);
            real_close(wake_w[fd]);
            wake_w[fd] = -1;
        }
        if (wake_r[fd] >= 0) { real_close(wake_r[fd]); wake_r[fd] = -1; }
        if (peer_of[fd] >= 0) { real_close(peer_of[fd]); peer_of[fd] = -1; }

        if (was_listener)
            _exit(0);
    }
    return real_close(fd);
}
"""


if __name__ == "__main__":
    result = run_soffice(sys.argv[1:])
    sys.exit(result.returncode)
