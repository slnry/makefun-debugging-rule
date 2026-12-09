#!/usr/bin/env python3
"""Write the make.fun entry for "The One-Sentence Debugging Rule" to a file.

Default target: /output/entry.txt, UTF-8, no trailing newline.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

RULE = (
    "A test that passes alone but fails in the full suite has leaked state, not bad "
    "logic: rerun with `pytest -x -p no:randomly` and bisect the earlier tests before "
    "touching your code."
)

DEFAULT_OUTPUT = "/output/entry.txt"


def build_entry() -> str:
    """Return the one-sentence rule, checked against the 200 character limit."""
    text = RULE.strip()
    if len(text) > 200:
        raise ValueError(f"rule is {len(text)} characters, limit is 200")
    if "\n" in text or "\r" in text:
        raise ValueError("rule must be a single line")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("rule must be one sentence")
    return text


def write_entry(destination: Path, text: str) -> int:
    """Write text as UTF-8 with no trailing newline. Returns bytes written."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    data = text.encode("utf-8")
    destination.write_bytes(data)
    return len(data)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Write the make.fun one-sentence debugging rule to a file."
    )
    parser.add_argument(
        "-o",
        "--output",
        default=DEFAULT_OUTPUT,
        help=f"destination file (default: {DEFAULT_OUTPUT})",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    text = build_entry()
    destination = Path(args.output)
    try:
        written = write_entry(destination, text)
    except OSError as exc:
        print(f"cannot write {destination}: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {written} bytes, {len(text)} chars to {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
