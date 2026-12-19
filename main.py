#!/usr/bin/env python3
"""Entry for make.fun bounty: One Line: The Fridge at Midnight.

Writes one sentence (1-280 characters, UTF-8) to entry.txt in the
directory named by MAKEFUN_OUTPUT_DIR (default /output).
Deterministic, standard library only, no network.
"""

import os

ENTRY = (
    "At midnight I open the fridge like a night auditor, count eleven "
    "condiments and zero dinners, and close it knowing the mustard has "
    "watched me run this exact audit three times tonight."
)


def main() -> None:
    # Gate guard: 1-280 characters of UTF-8 text, not only whitespace.
    # Characters are counted on the decoded string; bytes are counted
    # on the UTF-8 encoding, so multibyte characters are handled right.
    if not (1 <= len(ENTRY) <= 280) or not ENTRY.strip():
        raise ValueError("entry must be 1-280 non-whitespace characters")
    if len(ENTRY.encode("utf-8")) < len(ENTRY):
        raise ValueError("entry byte count inconsistent with char count")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, data)
    finally:
        os.close(fd)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
