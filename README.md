# Smallest Log Timing Extractor

[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/achields/smallest-log-timing-20261221/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/achields/smallest-log-timing-20261221/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)

Two lines of Python: one bytes regex finds every well-formed
`took=<digits>ms` field in the log file, exact integers sum them,
and malformed fields (signs, decimals, spaces, wrong units, wrong
case) simply never match. Run with `python3 main.py`; it reads the
single `.in` file in `$MAKEFUN_INPUT_DIR` and writes the matching
`.out` file in `$MAKEFUN_OUTPUT_DIR`. MIT licensed.
