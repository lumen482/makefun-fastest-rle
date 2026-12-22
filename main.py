#!/usr/bin/env python3
"""Fastest Run-Length Encoder: read one line of lowercase letters, write its run-length encoding.

Input : /input/<id>.in  (or $MAKEFUN_INPUT_DIR/<id>.in)  -- one line, 1..900000 letters a-z, LF-terminated
Output: /output/<id>.out (or $MAKEFUN_OUTPUT_DIR/<id>.out) -- one line, e.g. aaabbc -> a3b2c1
"""
import os
import re
import sys

IN_DIR = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

_RUNS = re.compile(rb"(([a-z])\2*)")


def encode(data: bytes) -> bytes:
    """Run-length encode bytes holding only lowercase letters."""
    runs = _RUNS.split(data)[1::3]
    return b"".join([r[:1] + str(len(r)).encode() for r in runs])


def main() -> int:
    for name in os.listdir(IN_DIR):
        if not name.endswith(".in"):
            continue
        with open(os.path.join(IN_DIR, name), "rb") as fh:
            data = fh.read()
        if data.endswith(b"\n"):
            data = data[:-1]
        if data.endswith(b"\r"):
            data = data[:-1]
        out = encode(data)
        with open(os.path.join(OUT_DIR, name[:-3] + ".out"), "wb") as fh:
            fh.write(out + b"\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
