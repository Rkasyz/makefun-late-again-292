#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

Writes a single original one-line excuse for being late to work to
/output/entry.txt. The gate requires UTF-8 text of 1 to 159 characters,
not only whitespace, so the program validates its own output before and
after writing, and writes atomically (temp file in the same directory,
fsync, os.replace) with mode 0644.

Standard library only. No network, no input files, no secrets.
"""

import os
import sys
import tempfile

LINE = (
    "My smart lock updated overnight and now only opens for my landlord, "
    "who is on holiday, so I was locked in my own flat until my neighbour "
    "woke up."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

MIN_CHARS = 1
MAX_CHARS = 159


def validate(text: str) -> None:
    """Check the entry against the competition gate."""
    if not isinstance(text, str):
        raise ValueError("entry is not text")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry is {len(text)} characters, gate needs "
            f"{MIN_CHARS}-{MAX_CHARS}"
        )
    if not text.strip():
        raise ValueError("entry is only whitespace")
    text.encode("utf-8")  # raises if not encodable


def main() -> int:
    validate(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    data = LINE.encode("utf-8")
    fd, tmp_path = tempfile.mkstemp(dir=OUTPUT_DIR, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(data)
            fh.flush()
            os.fsync(fh.fileno())
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, OUTPUT_PATH)
        # Fsync the directory so the rename itself is durable, not just
        # the file contents.
        dir_fd = os.open(OUTPUT_DIR, os.O_RDONLY)
        try:
            os.fsync(dir_fd)
        finally:
            os.close(dir_fd)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    with open(OUTPUT_PATH, "rb") as fh:
        written = fh.read()
    if written != data:
        raise RuntimeError("verification failed: entry.txt differs from the entry")
    validate(written.decode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
