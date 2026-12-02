#!/usr/bin/env python3
"""Write one line of text to /output/entry.txt.

Entry for the make.fun bounty "One Sentence of Programmer Horror"
($2.50, https://make.fun/bounty/u-hamsyh-one-sentence-of-programmer-horror-7adfc317),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. The dread comes from the work itself: a midnight deploy, logs in an unfamiliar font, and tests passing that should not exist. The scare is in the last clause.
"""

import os
from pathlib import Path

LINE = (
    "The deploy went out at midnight, the logs said 'everything is fine' in a font I've never seen, and the tests passed — all of them, including the ones I deleted."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
