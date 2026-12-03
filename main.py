"""One-Star Review, Written by the Cat — entry program.

A flat one-star review from a house cat about its owner's
work-from-home setup: the glowing box, the all-day fiction
of "work", and the one grievance that matters, an empty food
bowl since 8 a.m. The program writes exactly that single review
to /output/entry.txt. Pass a path as the first argument to write
somewhere else instead, which is handy for a local dry run.
"""

import sys
from pathlib import Path

ENTRY_LINE = (
    "One star. My human watches a glowing box all day and calls it "
    "work. My bowl has been empty since 8 a.m."
)

OUTPUT_PATH = Path("/output/entry.txt")

# 103 characters, inside the 1-130 character gate, and about 20
# words, the length the bounty asks the review to keep to.


def build_entry() -> str:
    """Return the entry line, enforcing the character gate."""
    line = ENTRY_LINE
    if not 1 <= len(line) <= 130:
        raise ValueError(f"entry is {len(line)} chars, gate allows 1-130")
    if not line.strip() or "\n" in line:
        raise ValueError("entry must be a single non-blank line")
    return line


def main(argv: list[str]) -> None:
    line = build_entry()
    target = Path(argv[1]) if len(argv) > 1 else OUTPUT_PATH
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != line + "\n":
        raise ValueError("round-trip check failed")
    print(f"wrote {target} ({len(line)} chars)")


if __name__ == "__main__":
    main(sys.argv)
