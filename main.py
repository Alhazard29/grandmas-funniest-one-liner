#!/usr/bin/env python3
"""Grandma's Funniest One-Liner: write grandma's text to /output/entry.txt."""

import os
import stat

_PARTS = (
    "Sweetie, Mrs. Alvarez brings soup Thursdays at 5:30 because I said ",
    "I'm fine. She said Walter said that. Walter's dead.",
)
LINE = "".join(_PARTS)
assert len(LINE) == 118, len(LINE)
assert 0 < len(LINE) <= 120
assert LINE.isascii() and "\n" not in LINE and LINE == LINE.strip()


def main() -> None:
    os.umask(0o022)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
