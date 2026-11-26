#!/usr/bin/env python3
"""Place the news-image entry where the grader looks for it.

This is the entry program for make.fun competition
news-image-20261126. The image itself is pre-rendered and shipped
in this repository as entry.png: one newspaper front page summing
up Thursday 26 November 2026 in 38 dated stories. All this
program does is copy that image, byte for byte, to the output
location the grader expects.

Only the Python 3.13 standard library is used, and the program
makes no network access.
"""
import os
import shutil
import sys


def pick_output_dir():
    """Return a writable directory for the output image.

    Prefer the directory named by MAKEFUN_OUTPUT_DIR when it is
    set and writable: create it if needed and prove it accepts a
    write with a tiny probe file that is removed again. If that
    directory is missing, unwritable, or unset, fall back to an
    `output` directory beside this file. The absolute output path
    is never assumed to exist or to be writable.
    """
    wanted = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if wanted:
        try:
            os.makedirs(wanted, exist_ok=True)
            probe_path = os.path.join(wanted, ".makefun-write-probe")
            with open(probe_path, "wb") as probe:
                probe.write(b"")
            os.remove(probe_path)
            return wanted
        except OSError:
            pass
    here = os.path.dirname(os.path.abspath(__file__))
    fallback_dir = os.path.join(here, "output")
    os.makedirs(fallback_dir, exist_ok=True)
    return fallback_dir


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source_path = os.path.join(here, "entry.png")
    if not os.path.isfile(source_path):
        print("entry.png not found next to main.py", file=sys.stderr)
        return 1
    out_dir = pick_output_dir()
    target_path = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source_path, target_path)
    with open(source_path, "rb") as source_file:
        expected_bytes = source_file.read()
    with open(target_path, "rb") as target_file:
        actual_bytes = target_file.read()
    if actual_bytes != expected_bytes:
        print("copy mismatch: output differs from entry.png",
              file=sys.stderr)
        return 1
    print(f"wrote {target_path} ({len(actual_bytes)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
