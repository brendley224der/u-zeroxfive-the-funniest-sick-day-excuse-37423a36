#!/usr/bin/env python3
"""The Funniest Sick-Day Excuse — make.fun bounty entry.

Writes a single funny sick-day excuse line to /output/entry.txt.
Pure standard library, fully deterministic: the same line on every run.
"""

import os

LINE = (
    "Won't be in today \u2014 I pulled a muscle reaching for the snooze button, "
    "and now I'm flat on the floor while my cat charges rent for the sunny spot."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise SystemExit("excuse line must be 1-200 characters, got %d" % len(LINE))
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print("Wrote %s (%d characters)" % (path, len(LINE)))


if __name__ == "__main__":
    main()
