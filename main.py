#!/usr/bin/env python3
"""Write the pajamas-all-day excuse entry for make.fun.

The premise is simple: five minutes in real pants was apparently
long enough for the couch to treat the absence as a disappearance.
Once a piece of furniture has filed paperwork on your behalf,
staying in pajamas for the rest of the day stops being laziness
and becomes the only responsible course of action.

This script exists to emit that one line exactly, byte for byte,
on every run. There is no templating, no random choice, and no
clock-dependent text, so repeated executions always produce an
identical entry.txt file.
"""

import os
import sys

# The exact one-line entry. It is stored as a single plain literal
# (split across two adjacent strings only for line-length hygiene)
# so nothing can reword it between runs.
ENTRY_TEXT = (
    "I wore real pants for five minutes and my couch filed a "
    "missing-person report, so the pajamas stay on all day."
)

# make.fun one-liner entries are capped at 200 characters.
MAX_LENGTH = 200
MIN_LENGTH = 1

# Characters that would break the single-line contract.
FORBIDDEN_CHARACTERS = ("\n", "\r", "\t", "\x00")


def validate_entry(text):
    """Return text unchanged if it is one clean, bounded line.

    Raises SystemExit with a plain explanation otherwise, so a
    malformed entry fails loudly instead of being written out.
    """
    if not isinstance(text, str):
        raise SystemExit("entry must be a string")
    if not text.strip():
        raise SystemExit("entry must not be empty or whitespace-only")
    for character in FORBIDDEN_CHARACTERS:
        if character in text:
            raise SystemExit(
                "entry must be one line without tab or NUL characters"
            )
    if text != text.strip():
        raise SystemExit("entry must not have leading/trailing whitespace")
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise SystemExit("entry must be between 1 and 200 characters")
    return text


def output_directory():
    """Resolve where entry.txt should be written.

    The MAKEFUN_OUTPUT_DIR environment variable wins when set and
    non-blank; otherwise a local "output" folder is used. The
    folder is created if needed and is never deleted, so other
    files sitting beside the entry are left untouched.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return configured if configured else "output"


def write_entry(text, folder):
    """Write text plus one trailing newline into folder/entry.txt."""
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    payload = (text + "\n").encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(payload)
    return path, len(payload)


def main():
    """Validate the entry, write it out, and report where it landed."""
    text = validate_entry(ENTRY_TEXT)
    path, size = write_entry(text, output_directory())
    print(f"wrote {path} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
