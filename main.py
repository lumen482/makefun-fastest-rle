#!/usr/bin/env python3
"""Fastest Run-Length Encoder: read one line of lowercase letters, write its run-length encoding.

Input : /input/<id>.in  (or $MAKEFUN_INPUT_DIR/<id>.in)  -- one line, 1..900000 letters a-z, LF-terminated
Output: /output/<id>.out (or $MAKEFUN_OUTPUT_DIR/<id>.out) -- one line, e.g. aaabbc -> a3b2c1

The work is one regex pass with a callback over each run (the answer for a run depends
on its length, which only the callback knows), kept as lean as possible:
  * a line with no repeated letter is a1b1...: one replace, no regex callback at all;
  * otherwise re.sub over runs, callback inlined to one concatenation per run.
"""
import os
import re
import sys

IN_DIR = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

_HAS_REPEAT = re.compile(rb"([a-z])\1")
_RUNS = re.compile(rb"([a-z])\1*")


def encode(data: bytes) -> bytes:
    if not _HAS_REPEAT.search(data):
        return data.replace(b"", b"1")[1:]
    return _RUNS.sub(_encode_run, data)


def _encode_run(m) -> bytes:
    run = m.group()
    return run[:1] + str(len(run)).encode()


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
        with open(os.path.join(OUT_DIR, name[:-3] + ".out"), "wb") as fh:
            fh.write(encode(data) + b"\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
