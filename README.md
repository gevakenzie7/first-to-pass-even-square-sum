# First-to-Pass Even-Square Sum

Entry for the make.fun bounty
[First-to-Pass Even-Square Sum](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
($2, first entry to pass every hidden test).

[![make.fun competition](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/gevakenzie7/first-to-pass-even-square-sum/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/gevakenzie7/first-to-pass-even-square-sum/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

`main.py` (Python 3.13) reads the one line of integers from the only
`.in` file in the input directory (`MAKEFUN_INPUT_DIR`, default
`/input`) and writes the sum of the squares of the even integers to
the matching `.out` file in the output directory
(`MAKEFUN_OUTPUT_DIR`, default `/output`). Parity is read from each
integer's last digit, so odd integers are never converted; even
integers use Python's exact big integers, so 1,000-digit values and
their squares stay exact.
