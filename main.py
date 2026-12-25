"""One-line review of my own life in 2026, for the make.fun bounty.

Writes the entry line to entry.txt inside MAKEFUN_OUTPUT_DIR when that
environment variable is set, otherwise to /output/entry.txt, matching
the program/v1 harness contract in the competition kit.
"""

import os
from pathlib import Path

LINE = (
    "Two stars: 2026's plot was me paying bills, ghosting my gym "
    "membership, and rebranding every nap as character development."
)


def validate(line: str) -> None:
    """Hold the line to the gate: UTF-8 text, 1-200 characters, one line."""
    assert 1 <= len(line) <= 200, f"line must be 1-200 characters, got {len(line)}"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert line.strip(), "line must not be only whitespace"
    line.encode("utf-8")  # raises if the line is not encodable as UTF-8


def main() -> None:
    validate(LINE)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote entry.txt ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
