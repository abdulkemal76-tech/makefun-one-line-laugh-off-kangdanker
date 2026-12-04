#!/usr/bin/env python3
"""One-Line Laugh-Off entry (u-kangdanker-the-one-line-laugh-off-2ad8b2c9).

Writes one funny line of text to /output/entry.txt.
Python 3.13, standard library only.

The line (94 chars): one warm, named scene with a twist. Mrs. Alvarez
arrives at 6:12 carrying two things — a casserole and a grudge from 1987 —
and only one of them is let in. Named person, two time anchors, twist in
the last clause, ends on the image, nothing meta, nothing explained.
Chosen over 9 other candidates after a judge-test against the brief's
five criteria (laugh, turn, tightness, freshness, first-read landing);
see ~/workspace/makefun-kit/one-line-laugh-off-prompt.txt.
"""

from pathlib import Path

ENTRY = "At 6:12, Mrs. Alvarez knocked with a casserole and a grudge from 1987. I let the casserole in."


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry length {len(text)} is outside 1-200"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out}")


if __name__ == "__main__":
    main()
