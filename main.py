"""The Excuse You Blurt Out After Wiping Production — entry program.

One line, at most 140 characters: the excuse a developer blurts
out in the first second after deleting the production database.
The tab said staging, so the migration ran on production, and
the 3 a.m. backup that was supposed to save the day is the one
that was deleted on Tuesday to save disk space. The program
writes exactly that line to /output/entry.txt. Pass a path as
the first argument to write somewhere else instead, which is
handy for a local dry run.
"""

import sys
from pathlib import Path

ENTRY_LINE = (
    "I ran the migration on production because the tab said staging, "
    "and the 3 a.m. backup is the one I deleted Tuesday to save disk space."
)

OUTPUT_PATH = Path("/output/entry.txt")

# 134 characters, inside the 1-140 character gate.


def build_entry() -> str:
    """Return the entry line, enforcing the character gate."""
    line = ENTRY_LINE
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry is {len(line)} chars, gate allows 1-140")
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
    if len(written.rstrip("\n")) != len(line):
        raise ValueError("written length differs from entry length")
    print(f"wrote {target} ({len(line)} chars)")


if __name__ == "__main__":
    main(sys.argv)
