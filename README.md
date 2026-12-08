# BTC Tomorrow: Sharpest Price Call Wins

[![make.fun](https://img.shields.io/badge/make.fun-bounty-7C3AED)](https://make.fun/competitions/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![BTC Tomorrow](https://img.shields.io/badge/BTC-Tomorrow%20Call-F7931A)](https://make.fun/competitions/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![Prize $2](https://img.shields.io/badge/prize-%242-22C55E)](https://make.fun/competitions/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

A make.fun bounty entry: a small deterministic program that writes
tomorrow's BTC call — one committed direction, one key catalyst, one exact
invalidation level — to `/output/entry.txt`.

## The call

> Tomorrow BTC runs to $50,000: the Anthropic-OpenAI joint statement that
> ignited Sunday's 7% snapback off Saturday's $40,875 low is still dragging
> risk capital back into crypto, and $47,500 has flipped from ceiling to
> launchpad. The call is dead on a daily close below $45,850.

## Why this call

- **Direction:** up to $50,000 on 9 Dec 2026, from ~$47,500 at build time
  (Finnhub/Binance BTC/USDT $47,455 at 2026-12-08 00:08 UTC; CoinGlass
  ~$47,854; Bybit/CoinGecko ~$47,797 the same morning).
- **Catalyst:** the Anthropic–OpenAI joint statement — the trigger widely
  tied to Sunday's ~7% rebound after Saturday's capitulation low of
  $40,875 (Dec 7 close $47,185, high $48,767). Risk appetite is rotating
  back into crypto and the momentum is still live inside the next 24h.
- **Invalidation:** a daily close below $45,850 — just under the Dec 7
  low ($45,867 Finnhub / $45,849 CoinEdition). Concrete, checkable, no
  hedging.

## Run

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=./out python3 main.py
```

No network, no dependencies, no secrets. Python 3.8+.

## Bounty

[BTC Tomorrow: Sharpest Price Call Wins](https://make.fun/competitions/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
— $2 prize pool, deadline 9 Dec 2026 07:00 WIB.
