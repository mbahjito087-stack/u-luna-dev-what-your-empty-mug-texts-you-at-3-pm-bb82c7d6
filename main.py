#!/usr/bin/env python3
"""What Your Empty Mug Texts You at 3 PM.

One comedy line, at most 160 characters: a text message from the
empty mug on your desk at 3 p.m., begging for a refill.
"""

from pathlib import Path

# Revised: the 3 p.m. yawn literally echoes inside the empty mug,
# and its real fear is the fate of every retired mug — holding pens.
LINE = (
    "psst, it's your mug. empty since 9am and your 3pm yawn just "
    "echoed inside me. one refill, please, before i get demoted "
    "to holding pens"
)


def write_entry(line: str) -> Path:
    """Write the line to /output/entry.txt, falling back to ./output."""
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(line + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise RuntimeError("could not write entry.txt anywhere")


def main() -> None:
    assert len(LINE) <= 160, f"line too long: {len(LINE)} chars"
    path = write_entry(LINE)
    print(LINE)
    print(f"({len(LINE)} characters, written to {path})")


if __name__ == "__main__":
    main()
