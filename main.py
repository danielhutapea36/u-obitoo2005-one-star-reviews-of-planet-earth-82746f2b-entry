#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth — make.fun entry.

Writes a single plain-text line: the funniest one-star review of Planet
Earth that fits in one line under 160 characters.

The line is a fixed, hand-written string (no randomness, no network, no
model calls), so every run produces byte-identical output. Before writing,
the program enforces the competition gate itself:

* exactly one line (no newline characters inside the text),
* 1 to 159 characters (UTF-8),
* not only whitespace.

It writes the line plus a trailing newline to ``entry.txt`` inside the
output directory (``$MAKEFUN_OUTPUT_DIR``, default ``/output``), then
reads the file back and verifies it matches exactly what was written.
"""

import os
import sys

LINE = (
    "One star. The lease says no pets, but the place came with "
    "8.7 million species and most of them bite."
)

MAX_CHARS = 159


def validate(line: str) -> None:
    """Enforce the competition gate; fail loudly instead of writing bad output."""
    if not line:
        raise ValueError("line is empty")
    if not line.strip():
        raise ValueError("line is only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line (no newline characters)")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"line is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    # Invisible characters would pass the gate while hiding in the
    # judged text (a zero-width space is not a visible character, so
    # the line would look shorter than it is). Reject them, and any
    # control character, outright.
    invisible = (
        "\u200b"  # zero-width space
        "\u200c"  # zero-width non-joiner
        "\u200d"  # zero-width joiner
        "\ufeff"  # byte order mark
        "\u00ad"  # soft hyphen
        "\u2060"  # word joiner
    )
    if any(ch in line for ch in invisible):
        raise ValueError("line must not contain invisible characters")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise ValueError("line must not contain control characters")


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # Read-back check: what is on disk must be exactly what we wrote.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE + "\n":
        raise ValueError("read-back check failed: entry.txt does not match")
    print(f"Wrote {len(LINE)}-character line to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
