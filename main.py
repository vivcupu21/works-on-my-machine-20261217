#!/usr/bin/env python3
"""Write the stored one-line excuse to the grader output directory."""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.txt")
    with open(source, "rb") as fh:
        raw = fh.read()
    text = raw.decode("utf-8")  # gate: output must be UTF-8 text
    if not 1 <= len(text) <= 280 or not text.strip():
        raise ValueError("entry.txt must be 1-280 characters, not only whitespace")
    configured = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    out_dir = os.path.expanduser(configured) if configured else "/output"
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.txt")
    if os.path.abspath(dest) == os.path.abspath(source):
        return  # already in place; copyfile onto itself would fail
    shutil.copyfile(source, dest)


if __name__ == "__main__":
    main()
