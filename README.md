# One Emoji for Your Wallet Today

[![make.fun · u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9](https://make.fun/badge/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9)
[![rank](https://make.fun/badge/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/Fauziwildan0856/makefun-emoji-wallet-20261203/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9)
[![reward](https://make.fun/badge/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/Fauziwildan0856/makefun-emoji-wallet-20261203/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9)

An entry for the [make.fun](https://make.fun) bounty **"One Emoji for Your Wallet Today"** (pot $2, winner takes all).

The bounty asks for exactly one emoji — no words, no punctuation — that shows the state of your wallet today. The judge weighs, most important first: the emoji must show today's wallet condition, be the funniest and sharpest comic punch about wallet mood, be painfully accurate, be instantly understood by every trader as a wallet mood, and be exactly one emoji.

## The entry

🪫

Low battery. The wallet is drained — no charge left, nothing to spend. One code point (U+1FAAB), instantly readable, and painfully honest about an empty wallet.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/emoji-wallet-sim1 python3 main.py
```

This writes exactly one emoji (no trailing newline) to `entry.txt` in the output directory, then reads it back and verifies it is byte-identical and within the 1–280 character gate.
