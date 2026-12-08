#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes tomorrow's BTC call (one coherent thesis, two sentences) to
/output/entry.txt. Fully deterministic and offline: the call was authored
at build time from live market data checked on 2026-12-08 ~00:08 UTC.

Live reference points used (checked 8 Dec 2026, ~07:08 WIB):
- BTC ~$47,455 (Finnhub, Binance BTC/USDT, 2026-12-08 00:08:33 UTC);
  CoinGlass ~$47,854 and Bybit/CoinGecko ~$47,797 the same morning.
- Saturday 6 Dec low ~$40,875, then a ~7% Sunday snapback (Dec 7 close
  $47,185, high $48,767) widely tied to the Anthropic-OpenAI joint
  statement pulling risk capital back into crypto.
- Dec 7 low $45,867 (Finnhub) / $45,849 (CoinEdition) -> invalidation
  set just under it at a daily close below $45,850.
"""

import os

CALL = (
    "Tomorrow BTC runs to $50,000: the Anthropic-OpenAI joint statement "
    "that ignited Sunday's 7% snapback off Saturday's $40,875 low is still "
    "dragging risk capital back into crypto, and $47,500 has flipped from "
    "ceiling to launchpad. "
    "The call is dead on a daily close below $45,850."
)


def main() -> None:
    # Gate mirror: the house gate accepts 1-400 UTF-8 characters.
    assert 1 <= len(CALL) <= 400, f"call is {len(CALL)} chars, gate needs 1-400"
    assert CALL.count(".") >= 2, "call must be two sentences"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL + "\n")
    print(f"Wrote {len(CALL)} characters to {path}")


if __name__ == "__main__":
    main()
