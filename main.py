#!/usr/bin/env python3
"""Write the one-line late excuse entry to the output location."""

import os
from pathlib import Path

ENTRY = "Sorry I'm late — the locksmith, Dana, got me back inside in ninety seconds, then locked us both out showing me how the spare key worked."


def output_path() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if raw:
        candidate = Path(raw)
        if candidate.suffix == ".txt":
            return candidate
        return candidate / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
