"""The Excuse You Blurt Out After Wiping Production — entry program.

One line, the excuse a developer blurts out in the first second
after deleting the production database. The program writes exactly
that line to /output/entry.txt. Pass a path as the first argument
to write somewhere else instead, which is handy for a local dry run.
"""

import sys
from pathlib import Path

ENTRY_TEXT = (
    "I ran it on prod because staging was down, and the backup I was "
    "counting on is the one I deleted on Tuesday to free up disk space."
)

OUTPUT_PATH = Path("/output/entry.txt")

# 130 characters, inside the 1-140 character gate.


def build_entry() -> str:
    """Return the entry text, enforcing the character gate.

    The gate counts characters, so the check runs on the raw text
    before the trailing newline is added on write.
    """
    text = ENTRY_TEXT
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry is {len(text)} chars, gate allows 1-140")
    if not text.strip():
        raise ValueError("entry must not be blank")
    return text


def main(argv: list[str]) -> None:
    text = build_entry()
    target = Path(argv[1]) if len(argv) > 1 else OUTPUT_PATH
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text + "\n", encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != text + "\n":
        raise ValueError("round-trip check failed")
    print(f"wrote {target} ({len(text)} chars)")


if __name__ == "__main__":
    main(sys.argv)
