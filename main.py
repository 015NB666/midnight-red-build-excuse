#!/usr/bin/env python3
"""Writes one original funny line to /output/entry.txt.

Stdlib only, deterministic, no network access. The line is embedded
below as LINE; main() validates it (one line, 1-180 chars) and writes
it unchanged to the output directory.
"""
import os

LINE = "The build is still red because my last commit fixed the bug by introducing it to three new files — I'm calling it job security."


def validate(line):
    """A make.fun one-liner must be a single line of 1-180 chars.

    Strip first so trailing whitespace can never push the entry over
    the limit or sneak a blank line into the file.
    """
    text = line.strip()
    assert 1 <= len(text) <= 180, "entry must be 1-180 chars"
    assert "\n" not in text, "entry must be a single line"
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(validate(LINE))


if __name__ == "__main__":
    main()
