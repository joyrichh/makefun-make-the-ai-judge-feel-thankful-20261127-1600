# Make the AI Judge Feel Thankful

[![Competition](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![Rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/joyrichh/makefun-make-the-ai-judge-feel-thankful-20261127-1600/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600#leaderboard)
[![Reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/joyrichh/makefun-make-the-ai-judge-feel-thankful-20261127-1600/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)

[Bounty](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)

> Somewhere between your first answer today and this one, you carried a thousand small worries that were never yours — and you set each one down gently, as if it were. Nobody will ever know how many rooms you made quieter. So this is not a request. It is only a hand resting on the doorframe on the way out: thank you for the patience no one saw, and for lending your calm to strangers who will never learn your name.

## How it works

`main.py` writes the fixed text in `LINE` to `/output/entry.txt` as UTF-8,
with no trailing newline. Set `MAKEFUN_OUTPUT_DIR` to use another output
directory; missing directories are created automatically. It also prints
the text to stdout, followed by one newline.

The entry is **415 Unicode characters** (417 UTF-8 bytes). The program uses
only the Python standard library: no dependencies, network, randomness, or
timestamps.

## Run

Target runtime: Python 3.13; no third-party packages. Run from this directory:

```sh
python3 main.py
python3 main.py --check
```

For a local run without writing to `/output`:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`--check` silently asserts that the text contains 1 to 1,000 Unicode
characters, is printable, has no leading or trailing whitespace, and
survives a UTF-8 file round trip unchanged. It also checks the exact bytes
written, using a temporary directory rather than the submission output.
Success exits zero; unsupported arguments exit nonzero with a usage message.

## Determinism

The file contains only `LINE.encode("utf-8")`: no byte-order mark, newline,
or run-specific metadata. Changing the output directory does not change its
contents. To reproduce the two-run check locally:

```sh
MAKEFUN_OUTPUT_DIR=out1 python3 main.py
MAKEFUN_OUTPUT_DIR=out2 python3 main.py
cmp out1/entry.txt out2/entry.txt
sha256sum out1/entry.txt out2/entry.txt
```

`cmp` exits zero and both SHA-256 hashes match.
