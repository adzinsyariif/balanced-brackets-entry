# Balanced Brackets Checker

[![make.fun bounty](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/adzinsyariif/balanced-brackets-entry/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/adzinsyariif/balanced-brackets-entry/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)

Entry for the make.fun bounty "First to pass: balanced brackets checker".

For each line of the input file, the program reports whether that line's
brackets are balanced and properly nested. Only the six characters
`()[]{}` count; every other character is ignored entirely, wherever it
stands. Lines end at LF and nowhere else, so empty lines anywhere in the
file (including first and last) each get their own verdict.

## How it works

`main.py` (Python 3.13, standard library only) reads the single
`/input/<id>.in` file as raw bytes — the six bracket characters are
ASCII and never occur inside a multi-byte UTF-8 sequence, so byte
scanning counts exactly those characters and ignores BOMs, NULs, emoji,
quotes, backslashes and look-alike brackets automatically. It splits on
LF bytes only, checks each line with an explicit stack of expected
closers (no recursion, so arbitrarily deep nests are fine), and writes
one lowercase `true` or `false` per line, LF-terminated, to
`/output/<id>.out`. For local grading it honours `MAKEFUN_INPUT_DIR` /
`MAKEFUN_OUTPUT_DIR` when set, defaulting to `/input` and `/output`.

## License

MIT — see [LICENSE](LICENSE).
