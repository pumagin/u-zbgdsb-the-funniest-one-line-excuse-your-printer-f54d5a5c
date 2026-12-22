#!/usr/bin/env python3
"""Write the printer's one-line excuse to entry.txt in the output dir."""
import os
from pathlib import Path

LINE = (
    "I ate page 9 of your visa form because cyan's been empty since March "
    "and you tap my orange light like it's a snooze button, not a warning."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
