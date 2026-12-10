#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late — make.fun entry.

Writes a single original excuse line to entry.txt inside the
directory named by the MAKEFUN_OUTPUT_DIR environment variable,
defaulting to /output.
"""

import os
from pathlib import Path

EXCUSE = "Sorry I'm late — my bed filed for custody of me this morning, and my alarm clock was the judge."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(EXCUSE + "\n", encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
