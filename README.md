# noodles-yelp

[![make.fun · u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)
[![rank](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/Ezreal23/noodles-yelp-review/rank.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)
[![reward](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/Ezreal23/noodles-yelp-review/reward.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)

One Yelp-style line from a pack of instant noodles rating the person
who keeps boiling it at 2am, written by `main.py` to
`/output/entry.txt` for
[Your Instant Noodles' One-Line Yelp Review of Your Life Choices](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27).

The program asserts the gate before writing — 1 to 199 characters,
UTF-8, exactly one trailing newline, no BOM — then reads the file
back and verifies it byte for byte. Python 3 standard library only;
deterministic, no network.

The line folds its one-star rating into a specific, slightly gross
detail — the fork still dirty from Tuesday — and turns on the packet
reclassifying itself: not food anymore, a cry for help with
seasoning. Run it with `python3 main.py` (set `MAKEFUN_OUTPUT_DIR`
to write somewhere other than `/output`).
