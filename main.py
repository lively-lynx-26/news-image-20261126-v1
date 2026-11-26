#!/usr/bin/env python3
"""Copy entry.png to the grader output directory.

News-image entry for make.fun competition news-image-20261126.
Python 3.13 standard library only, no network access. The program
copies the image the repository ships, byte for byte, into the
output directory and verifies the copy afterwards.
Rewritten from scratch in the finish session, 26 Nov 2026.
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path


def pick_output_dir() -> Path:
    """Choose the output directory, probing writability first."""
    requested = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    if requested:
        candidate = Path(requested)
        try:
            candidate.mkdir(parents=True, exist_ok=True)
            probe = candidate / ".makefun-write-probe"
            probe.write_bytes(b"probe")
            probe.unlink()
            return candidate
        except OSError:
            pass
    fallback = Path(__file__).resolve().parent / "output"
    fallback.mkdir(parents=True, exist_ok=True)
    return fallback


def sha256_of(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        print("entry.png not found next to main.py", file=sys.stderr)
        return 1
    out_dir = pick_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(source, target)
    if sha256_of(source) != sha256_of(target):
        print("copy verification failed: hashes differ", file=sys.stderr)
        return 1
    print(f"wrote {target} ({target.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
