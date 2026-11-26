#!/usr/bin/env python3
"""Name the Robot Band — make.fun entry.

Writes one funny robot band name plus a few words on its hit song
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import hashlib
import os
import sys

LINE = "The Firmware Updates \u2014 their hit 'Please Do Not Turn Off Your Device' has been stuck at 99% for six years."


def output_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def validate(text: str) -> None:
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if not (1 <= len(text) <= 200):
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    text.encode("utf-8")


def main() -> int:
    validate(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    # Read back and verify the written bytes match the line exactly.
    with open(path, "rb") as f:
        written = f.read()
    if written != LINE.encode("utf-8"):
        raise ValueError("output mismatch: written bytes differ from entry")
    print("wrote %s (%d chars, md5 %s)" % (path, len(LINE), hashlib.md5(written).hexdigest()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
