# Bitcoin Price Call v2 — One Number, One Case

[![competition](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![rank](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/adelbudi88-crypto/oneliner-bitcoin-call-v2/rank.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![reward](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/adelbudi88-crypto/oneliner-bitcoin-call-v2/reward.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)

One specific Bitcoin price for 21:00 WIB 5 Dec 2026, with the reasoning that produces it.

**Entry (241 chars):** $46,537 at 21:00 WIB 5 Dec. Bitcoin crashed 15.2% in 24 hours to a 44,599 low, still falling with no bounce yet; a 23.6% retracement of the 52,810-to-44,599 drop lands exactly at 46,537. Wrong if an hourly close falls below the 44,000 level.

**Numbers (CoinGecko, fetch 5 Des 2026 07:15:21 WIB):** spot $44,598.78, low 24h $44,598.78, high 24h $52,809.69, change −15.17%. Target = low + 0.236 × (high − low) = $46,536.56 → $46,537. Invalidation = low − ~$500 floored to $44,000 (no hourly close below it yet).

Run `python3 main.py` — writes the entry to `/output/entry.txt`, deterministic.
