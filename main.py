# Entry for "Sum up 6 December's world news in one image" (make.fun).
#
# What this program does: it takes entry.png — the six-story front page
# for Sunday 6 December 2026 sitting next to this file (SOURCES.md records
# where each headline was verified) — and writes it into the output
# directory. Nothing is generated, fetched, or changed: the same bytes go
# out on every run.
#
# Python 3.13, standard library only. Run with:
#     MAKEFUN_OUTPUT_DIR=out python3 main.py

import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
IMAGE = "entry.png"
MAGIC = b"\x89PNG\r\n\x1a\n"


def fail(message: str) -> int:
    print(message, file=sys.stderr)
    return 1


def main() -> int:
    src = HERE / IMAGE
    if not src.is_file():
        return fail(f"{IMAGE} is missing from the repository")
    with open(src, "rb") as handle:
        if handle.read(len(MAGIC)) != MAGIC:
            return fail(f"{IMAGE} is not a PNG file")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / IMAGE
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    src_size = os.path.getsize(src)
    if os.path.getsize(dst) != src_size:
        return fail("copy size mismatch")
    print(f"wrote {dst} ({src_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
