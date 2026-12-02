#!/usr/bin/env python3
"""Duskline Dinner Table — The Dinner Table Argument Line.

One sentence (<=180 chars): an unpopular food opinion sharp enough to
start an argument at any dinner table.
"""
import os
import sys

ENTRY = (
    "Pineapple on pizza is fine \u2014 the real crime is cutting the crust off, "
    "throwing away the handle and calling it taste."
)
MAX_CHARS = 180


def _validate_entry(text: str) -> None:
    if not isinstance(text, str):
        raise ValueError("entry must be str")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\r" in text or "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    if len(text) < 1:
        raise ValueError("entry must not be empty")
    # One sentence: exactly one sentence-terminating period.
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> int:
    try:
        _validate_entry(ENTRY)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        return 0
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        return 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
