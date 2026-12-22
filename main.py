#!/usr/bin/env python3
"""Write the pajamas-all-day excuse entry for make.fun.

The joke lands on a couch treating five minutes of real pants
as a disappearance worth reporting, so staying in pajamas is
framed as the only responsible response. This script keeps
that single line byte-for-byte stable on every run.
"""

import os
import sys

# The exact one-line entry, kept as a plain literal so there is
# no templating step that could drift between runs.
ENTRY_TEXT = (
    "I wore real pants for five minutes and my couch filed a "
    "missing-person report, so the pajamas stay on all day."
)

MAX_LENGTH = 200


def validate_entry(text):
    """Reject anything that is not one clean, bounded line."""
    if not isinstance(text, str):
        raise SystemExit("entry must be a string")
    if not text or not text.strip():
        raise SystemExit("entry must not be empty or whitespace-only")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be exactly one line")
    if "\t" in text or "\x00" in text:
        raise SystemExit("entry must not contain tab or NUL characters")
    if text != text.strip():
        raise SystemExit("entry must not have leading/trailing whitespace")
    if not 1 <= len(text) <= MAX_LENGTH:
        raise SystemExit("entry must be between 1 and 200 characters")
    return text


def output_directory():
    """Resolve the output folder without deleting anything."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return configured if configured else "output"


def main():
    text = validate_entry(ENTRY_TEXT)
    folder = output_directory()
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    payload = (text + "\n").encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(payload)
    print(f"wrote {path} ({len(payload)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
