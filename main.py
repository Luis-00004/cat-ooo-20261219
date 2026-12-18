#!/usr/bin/env python3
"""Cat's Out-of-Office — keyboard-walk typing-accident entry.

Writes one text line to /output/entry.txt (or to an optional argv path
for local testing). Standard library only.
"""

import sys
from pathlib import Path

ENTRY = (
    "Auto-reply: asdfghjkl;;;; — translation: my human is on vacation, "
    "I set this up by walking on the keyboard, and I've already deleted "
    "three meetings by sitting on Delete."
)


def main() -> int:
    output = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
