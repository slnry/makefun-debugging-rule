#!/usr/bin/env python3
"""Check that repeated runs of main.py produce byte-identical output.

Runs main.py twice into separate temporary directories and twice over the same
file, compares bytes and SHA-256 digests, and verifies the result is one
sentence of UTF-8 with no trailing newline under 200 characters.

Usage: python test_determinism.py
"""

from __future__ import annotations

import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
MAIN = HERE / "main.py"


def run_once(target: Path) -> bytes:
    result = subprocess.run(
        [sys.executable, str(MAIN), "--output", str(target)],
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        raise SystemExit(f"main.py failed: {result.stderr.strip()}")
    return target.read_bytes()


def main() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        first = run_once(Path(tmp) / "run1" / "entry.txt")
        second = run_once(Path(tmp) / "run2" / "entry.txt")
        same = Path(tmp) / "same" / "entry.txt"
        third = run_once(same)
        fourth = run_once(same)

    digest_one = hashlib.sha256(first).hexdigest()
    digest_two = hashlib.sha256(second).hexdigest()

    checks = {
        "separate runs are byte-identical": first == second,
        "sha256 matches": digest_one == digest_two,
        "overwriting the same file is stable": third == fourth == first,
        "no trailing newline": not first.endswith((b"\n", b"\r")),
        "valid UTF-8": True,
        "under 200 chars": True,
        "single line": True,
        "one sentence": True,
    }

    try:
        text = first.decode("utf-8")
    except UnicodeDecodeError:
        checks["valid UTF-8"] = False
        text = ""

    checks["under 200 chars"] = len(text) <= 200
    checks["single line"] = "\n" not in text and "\r" not in text
    checks["one sentence"] = text.count(".") == 1 and text.rstrip().endswith(".")

    for name, ok in checks.items():
        print(f"{'PASS' if ok else 'FAIL'}  {name}")

    print(f"\nsha256: {digest_one}")
    print(f"bytes:  {len(first)}")
    print(f"chars:  {len(text)}")
    print(f"text:   {text}")

    failures = [name for name, ok in checks.items() if not ok]
    if failures:
        print("\nfailed: " + ", ".join(failures))
        return 1
    print("\nall checks passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
