import os
import re

# DRAFT: Bitcoin Price Call v2 — one number, one case.
# Target 21:00 WIB 5 Dec 2026. Numbers recomputed live at build time.
# Source: CoinGecko, fetch 2, 5 Des 2026 07:15:21 WIB (00:15:21 UTC).
#   spot $44,598.78 | low 24h $44,598.78 | high 24h $52,809.69 | change -15.17%
#   range $8,210.91 | 23.6% retracement = 44,598.78 + 0.236 x 8,210.91 = $46,536.56 -> $46,537
#   invalidation = low - ~$500, floored to $100 = $44,000 (no hourly close below it yet)
ENTRY = (
    "$46,537 at 21:00 WIB 5 Dec. Bitcoin crashed 15.2% in 24 hours to a "
    "44,599 low, still falling with no bounce yet; a 23.6% retracement of "
    "the 52,810-to-44,599 drop lands exactly at 46,537. Wrong if an hourly "
    "close falls below the 44,000 level."
)

HEDGE = ["could", "maybe", "might", "likely", "between", "range", "~"]

# Internal consistency (recomputed from the ROUNDED levels printed in the text):
#   44,599 + 0.236 x (52,810 - 44,599) = 44,599 + 1,937.80 = 46,536.80 -> $46,537
#   matches the target exactly; the $0.24 gap is the same rounding class as v1.
# Uniqueness (checked by builder at build time, 5 Des ~07:16 WIB):
#   "46,537" 0x in 2,703 titles + 0x in 199 sampled real texts;
#   "44,599" 0x/0x; "52,810" 0x/0x; "44,000" appears 1x title + 2x sample
#   texts as OTHER entries' numbers (never as a target of ours) — full entry
#   text itself is unique. Zone $46-46.9k: 3/199 in the v2 census (nearly empty).


def main():
    text = ENTRY
    assert 1 <= len(text) <= 280, f"length {len(text)} out of gate"
    prices = re.findall(r"\$\d{2},\d{3}", text)
    assert len(prices) == 1, f"expected exactly 1 price, got {prices}"
    assert "21:00" in text and "5 Dec" in text, "missing time/date"
    low = text.lower()
    assert not any(w in low for w in HEDGE), "hedge word found"
    levels = re.findall(r"\b\d{2},\d{3}\b", text)
    assert len(levels) >= 2, f"expected >=2 level numbers, got {levels}"
    assert all(ord(c) < 128 for c in text), "non-ASCII found"
    outdir = "/output"
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)
    print(f"chars={len(text)} prices={prices} levels={levels}")


if __name__ == "__main__":
    main()
