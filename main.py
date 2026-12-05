"""Bitcoin closing price on 7 December 2026 -- make.fun text entry.

Price basis (fetched fresh from the Binance public API at 20:31 UTC,
5 December 2026): spot BTC/USDT $43,250.02. Daily closes: 30 November
$59,613, 3 December $52,853, 4 December $45,500. The 5 December candle
so far ran from a flush low of $40,833 up to $45,938.

Derivation: the crash from the 30 November close ($59,613) to the
5 December flush low ($40,833) is a drop of $18,780. A 25% retrace of
that drop is $40,833 + 0.25 * $18,780 = $45,528, which converges on
the 4 December close of $45,500 -- the level the market already
printed and held after the flush. Two independent anchors (the
retrace arithmetic and the prior daily close) point at the same
number, so the call is $45,500 for the Binance BTC/USDT daily
close on 7 December, void if a daily close prints below $40,833.

The entry text is fixed and deterministic: no network, no clock, no
randomness. It is written to entry.txt in the output directory.
"""

import os
import shutil

ENTRY = (
    "$45,500: Bitcoin's Binance BTC/USDT daily close on 7 December, "
    "as the 25% retrace of the $18,780 fall from the 30 November close "
    "($59,613) to the 5 December low ($40,833) lands at $45,528, on "
    "the 4 December close, with a close under $40,833 voiding the call."
)


def main():
    out = os.environ.get("MAKEFUN_OUT", "/output")
    os.makedirs(out, exist_ok=True)
    for name in os.listdir(out):
        path = os.path.join(out, name)
        if os.path.isdir(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
    assert ENTRY.strip() == ENTRY, "entry must not be padded"
    assert ENTRY.strip(), "entry must not be blank"
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
