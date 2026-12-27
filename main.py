"""The Funniest One-Line Excuse Your Coffee Machine Gave for Being Slow on Monday.

The machine is not broken; it is mirroring its owner. Four snoozes set
the pace, so the brew politely keeps the same tempo.
"""

from pathlib import Path

ENTRY = "I heard your alarm snooze four times; I matched your energy."
OUTPUT_PATH = Path("/output/entry.txt")


def write_entry(path: Path = OUTPUT_PATH) -> Path:
    """Write the one-line entry, creating the output directory if needed."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")
    return path


def main() -> None:
    write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()
