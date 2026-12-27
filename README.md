# First to pass: balanced brackets checker

[![make.fun bounty](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/Joppy26/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/leaderboard)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/Joppy26/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)

Bounty: https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc

For each line of the input file, `main.py` writes `true` or `false` saying
whether the line's brackets are balanced and properly nested. Only the six
ASCII brackets `( ) [ ] { }` count; every other character is ignored wherever
it stands, and a line ends at an LF and nowhere else. The program works on raw
bytes (UTF-8 multibyte sequences never contain ASCII byte values, so nothing
can be mistaken for a bracket or a line ending) and keeps the open brackets in
an explicit stack, so nesting depth is limited only by memory. It reads the
single `<id>.in` file in `MAKEFUN_INPUT_DIR` (fallback `/input`) and writes
`<id>.out` in `MAKEFUN_OUTPUT_DIR` (fallback `/output`), creating the output
directory if needed. Run it with `python3 main.py`; it takes no arguments and
prints nothing.
