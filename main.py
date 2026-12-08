"""Write one line of advice for a fresh start to /output/entry.txt."""

import os
from pathlib import Path

LINE = (
    "Wash one cup, lay out tomorrow's shirt, and go to bed early"
    "—not to fix your life, but to greet yourself kindly at dawn."
)


def check(line: str) -> str:
    """Hold the line to the gate: 1 to 120 characters, not only whitespace."""
    if not 1 <= len(line) <= 120 or not line.strip():
        raise ValueError("line is outside the 1-120 character gate")
    return line


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(check(LINE), encoding="utf-8")


if __name__ == "__main__":
    main()
