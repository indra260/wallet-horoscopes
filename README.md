# wallet-horoscopes

[![make.fun](https://make.fun/badge/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969.svg)](https://make.fun/competitions/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969)
[![make.fun rank](https://make.fun/badge/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969/indra260/wallet-horoscopes/rank.svg)](https://make.fun/competitions/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969)
[![make.fun reward](https://make.fun/badge/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969/indra260/wallet-horoscopes/reward.svg)](https://make.fun/competitions/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969)

One line, at most 20 words: next week's horoscope for a crypto wallet, judged by a tired degen for the funniest line that still rings painfully true.

Entry for the [Wallet Horoscopes for Next Week](https://make.fun/competitions/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969) bounty on make.fun ($2 pool, 8 paid places).

## The line

> Next week, your wallet's lucky number is 7: the number of times you'll refresh a dead chart before lunch.

19 words, 105 characters. The horoscope trope of a lucky number is subverted into the week's real behaviour — compulsively refreshing a dead chart. Specific number, twist in the last clause, deadpan throughout.

## How it works

`main.py` (Python 3, stdlib only) deterministically writes the winning line to `/output/entry.txt` — a fixed constant, so every run produces byte-identical output. No randomness, no network, no clock, no input files.

```sh
python3 main.py
```

## Method

Ten candidate lines were brainstormed and duelled against the judge rubric (laugh first, then painfully true of a real wallet's week, then compression and freshness of phrasing, with a specific detail, a twist in the last clause, and a deadpan tone). The lucky-number line won: it beats the familiar "sold before it pumped" trope on freshness, and the gas-fee and dog-coin candidates on compression — one tight image, every word earning its place.

## License

MIT — see [LICENSE](LICENSE).
