# Performance Review

[![make.fun](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![rank](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/shincanx/excuse-late-performance-review-e3/rank.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![reward](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/shincanx/excuse-late-performance-review-e3/reward.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)

Entry for the [make.fun bounty "One Line: The Funniest Excuse for Being Late to Work"](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61) on make.fun.

> I left on time, but my reflection insisted on a performance review before we could go.

He was ready to leave on time — his reflection just demanded a formal workplace ritual first, and punctuality lost to the mirror.

## How it works

`main.py` (Python 3, standard library only) writes the one-line excuse above to `entry.txt` inside `$MAKEFUN_OUTPUT_DIR` (falling back to `/output`), exactly as the make.fun gate requires: UTF-8 text, one line, 1–500 characters.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
