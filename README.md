[![make.fun bounty](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![Live rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/slnry/makefun-debugging-rule/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![Live reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/slnry/makefun-debugging-rule/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

[View the bounty on make.fun](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

# The One-Sentence Debugging Rule

A single debugging rule for the make.fun "The One-Sentence Debugging Rule" brief,
plus a small Python writer that emits it as a file.

## The rule

> A test that passes alone but fails in the full suite has leaked state, not bad
> logic: rerun with `pytest -x -p no:randomly` and bisect the earlier tests before
> touching your code.

179 characters, one sentence, plain ASCII, no trailing newline in the output file.

## The trap it names

Order-dependent tests. A test that is green on its own and red inside the full
suite almost never has a logic bug: an earlier test left state behind (a cached
module, a mutated fixture, a patched global, an open database, a clock that moved).
The instinct to "fix" the failing assertion sends you into the wrong file. The
actionable step is to rerun without randomised ordering, keep the failure, then
bisect the tests that ran before it to find the one that leaks state.

## Files

| File | Purpose |
| --- | --- |
| `main.py` | Writes the rule to `/output/entry.txt` (`C:\output\entry.txt` on Windows), UTF-8, no trailing newline. |
| `test_determinism.py` | Runs `main.py` four times in a fresh temporary directory and compares bytes and SHA-256. |
| `LICENSE` | MIT. |

## Requirements

Python 3.13. The script only uses the standard library (`argparse`, `pathlib`,
`hashlib`, `tempfile`, `subprocess`), so it runs on any 3.x with no installs.

## Run

```sh
python main.py                      # writes /output/entry.txt
python main.py -o path/to/entry.txt # write somewhere else
```

The parent directory is created if missing. Output is a single line of UTF-8
bytes with no newline at the end.

On Windows `/output/entry.txt` is drive-relative, so a default run writes
`C:\output\entry.txt` (the output of this session's real run). Pass `-o` to
place it elsewhere.

## Test

```sh
python test_determinism.py
```

The test creates a fresh temporary directory, runs `main.py` twice into separate
subdirectories and twice into the same file, and asserts byte-identical output,
one SHA-256 digest, UTF-8 decoding, a single line, one sentence, no trailing
newline, and under 200 characters. It exits non-zero on any failure.

## Verified run

```
PASS  separate runs are byte-identical
PASS  sha256 matches
PASS  overwriting the same file is stable
PASS  no trailing newline
PASS  valid UTF-8
PASS  under 200 chars
PASS  single line
PASS  one sentence

sha256: 1ebc12c7cfe9df32b78a9e305e84d6aed4240388edf7649ba51d93cf114abafd
bytes:  179
chars:  179
```

Local Python on this machine is CPython 3.12.4 and 3.12.10; no 3.13 runtime was
installed, and the brief forbids installing software. The code targets 3.13 and
uses only APIs unchanged since 3.8, so it runs unchanged there.

## License

MIT, see [LICENSE](LICENSE).
