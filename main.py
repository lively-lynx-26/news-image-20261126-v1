#!/usr/bin/env python3
"""Copy entry.png to the output directory.

The entry for make.fun competition news-image-20261126 is a single
pre-rendered image: a newspaper front page summing up Thursday
26 November 2026 in 38 dated stories. This program just places the
image where the grader expects it, byte-for-byte.

Python 3.13 standard library only. No network access.
"""
import os
import shutil
import sys


def resolve_output_dir():
    """Pick a writable output directory.

    The grader sets MAKEFUN_OUTPUT_DIR; use it when it points at a
    writable directory. Otherwise fall back to an `output` directory
    next to this file. Never assume /output exists or is writable,
    and never delete the output directory itself.
    """
    wanted = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if wanted:
        try:
            os.makedirs(wanted, exist_ok=True)
            probe = os.path.join(wanted, ".makefun-write-probe")
            with open(probe, "wb") as fh:
                fh.write(b"")
            os.remove(probe)
            return wanted
        except OSError:
            pass
    here = os.path.dirname(os.path.abspath(__file__))
    fallback = os.path.join(here, "output")
    os.makedirs(fallback, exist_ok=True)
    return fallback


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        print("entry.png not found next to main.py", file=sys.stderr)
        return 1
    out_dir = resolve_output_dir()
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, target)
    # Verify the copy is byte-identical before reporting success.
    with open(source, "rb") as fh:
        expected = fh.read()
    with open(target, "rb") as fh:
        actual = fh.read()
    if actual != expected:
        print("copy mismatch: output differs from entry.png",
              file=sys.stderr)
        return 1
    print(f"wrote {target} ({len(actual)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
