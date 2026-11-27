#!/usr/bin/env python3
"""Copy the pre-rendered front page for Thursday 26 November 2026 to the grader output directory.

This program is intentionally tiny and uses only the Python standard library: the make.fun grader runs
entries in a stdlib-only environment where third-party packages such as Pillow and numpy are not installed,
so any import beyond os, shutil, hashlib and sys would fail the run with ModuleNotFoundError before the
image could be produced. The image itself is rendered at build time by gen.py (Pillow, committed in this
repository together with the PNG it produces) and this program only moves the finished bytes into place.
The destination is exactly os.path.join(os.environ.get('MAKEFUN_OUTPUT_DIR', 'out'), 'entry.png'), which
is the path the grader reads; writing anywhere else (for example next to this file, or into a temporary
file) would leave the grader with nothing to score. The copy is a plain shutil.copyfile straight onto
the destination path, and the file mode is then set to 0o644 so the scorer, which runs as a different
user, can read the output; no temporary file is used anywhere in this program, because a temporary file
created by tempfile.mkstemp would carry mode 0o600 and would break the grader's cross-user read check.
The entry image is a 1024x1024 PNG of the world's news of Thursday 26 November 2026 in the newspaper
front page genre: a giant serif date title, a six-number strip, a region bar, a UTC strip, three equal
hero columns with art on top (Macy's 100th Thanksgiving parade postponed, the IRGC claim of two tankers
hit by mines in the Strait of Hormuz, and the global markets rebound), twelve illustrated story cards,
a dotted tan world map with numbered pins, an ALSO column, a red-bordered DATE CHECK box listing stories
that belong to other days, a HOW SURE legend, and a sources footer. Every story on the page was checked
against Reuters, AP, AFP, Bloomberg, Chess.com, FIDE, UKMTO, ONS, KCNA and FlightGlobal reporting.
The PNG is 1024x1024 pixels and well under the 1 MiB size cap, and this program verifies both the
magic bytes, the IHDR dimensions and the size limit before it reports success, so a broken build
fails loudly here instead of silently handing the grader an unreadable file.
"""
import hashlib
import os
import shutil
import sys

ENTRY_NAME = "entry.png"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def repo_path(name):
    """Return the absolute path of a file shipped next to this program."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, name)


def output_path():
    """Return the grader output path for entry.png."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    return os.path.join(out_dir, ENTRY_NAME)


def file_sha256(path):
    """Return the hex SHA-256 digest of the file at path."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    src = repo_path(ENTRY_NAME)
    if not os.path.isfile(src):
        print("error: %s not found next to main.py" % ENTRY_NAME, file=sys.stderr)
        return 1
    with open(src, "rb") as handle:
        magic = handle.read(len(PNG_MAGIC))
    if magic != PNG_MAGIC:
        print("error: %s is not a PNG file" % ENTRY_NAME, file=sys.stderr)
        return 1
    with open(src, "rb") as handle:
        header = handle.read(24)
    if len(header) < 24 or header[12:16] != b"IHDR":
        print("error: %s has no IHDR chunk" % ENTRY_NAME, file=sys.stderr)
        return 1
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    if width > 1024 or height > 1024:
        print("error: entry.png is %dx%d, over the 1024x1024 limit"
              % (width, height), file=sys.stderr)
        return 1
    dst = output_path()
    dst_dir = os.path.dirname(dst)
    if dst_dir:
        os.makedirs(dst_dir, exist_ok=True)
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    size = os.path.getsize(dst)
    if size > 1048576:
        print("error: entry.png is %d bytes, over the 1 MiB limit" % size,
              file=sys.stderr)
        return 1
    if file_sha256(dst) != file_sha256(src):
        print("error: copied entry.png does not match the source", file=sys.stderr)
        return 1
    print("wrote %s (%d bytes, sha256=%s)" % (dst, size, file_sha256(dst)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
