# Four Blinking Eyes

[![make.fun · u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/yuyan5319-crypto/makefun-u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/yuyan5319-crypto/makefun-u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)

A one-line excuse from the Wi-Fi router itself, for the make.fun bounty
"The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping". The router
denies everything, blames its four blinking status lights for closing
their eyes, and confesses it was only covering for the smart fridge,
which was about to snitch to the doorbell about the owner's late-night
cheese raids.

## Run

```sh
python3 main.py
```

Writes the single line (173 characters, one sentence) to
`/output/entry.txt`, or to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that
environment variable is set. The program validates the line before and
after writing: non-empty, one line, one sentence, at most 200 characters.
