#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You — one-line plant review.

Writes the entry line to /output/entry.txt (or argv[1]).
The program checks the bounty gate itself before writing:
1-199 characters, UTF-8, not only whitespace, no trailing space,
no control characters, exactly one line.
"""
import hashlib
import os
import sys

LINE = "Five stars for effort, one for watering. I have been photosynthesizing out of spite since March."


def check(line):
    if not (1 <= len(line) <= 199):
        raise SystemExit(f"gate: length {len(line)} not in 1-199")
    if not line.strip():
        raise SystemExit("gate: line is only whitespace")
    if line != line.strip():
        raise SystemExit("gate: leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("gate: line must be a single line")
    if any(ord(ch) < 32 for ch in line):
        raise SystemExit("gate: control character found")
    line.encode("utf-8")
    if "  " in line:
        raise SystemExit("gate: double space found")
    if not line.endswith("."):
        raise SystemExit("gate: line must end with a full stop")
    # On-task guard: the line must be the plant's own review of its
    # caretaker, naming the watering and speaking in the plant's voice
    # (photosynthesizing), in review form (a star rating).
    if "watering" not in line or "photosynthesizing" not in line:
        raise SystemExit("guard: line must name the watering and speak as the plant")
    if "stars" not in line:
        raise SystemExit("guard: line must read as a review with a star rating")


def main():
    check(LINE)
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    data = LINE.encode("utf-8")
    with open(out, "wb") as f:
        f.write(data)
    with open(out, "rb") as f:
        back = f.read()
    if back != data:
        raise SystemExit("verify: read-back differs from written bytes")
    print(hashlib.sha256(data).hexdigest())


if __name__ == "__main__":
    main()
