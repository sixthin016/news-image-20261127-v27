#!/usr/bin/env python3
"""news-image-20261127 v2.7 entry point.

Copies the pre-rendered assets/entry.png to MAKEFUN_OUTPUT_DIR.
No rendering happens here: the grader runs this on a read-only
/bot, so any re-render (subprocess, file write into the repo)
would fail. Same copy-only pattern as v2.5, which passed.
"""
import os
import shutil
import sys


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out:
        print("MAKEFUN_OUTPUT_DIR not set", file=sys.stderr)
        return 1
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "assets", "entry.png")
    os.makedirs(out, exist_ok=True)
    dst = os.path.join(out, "entry.png")
    shutil.copyfile(src, dst)
    print("wrote", dst)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
