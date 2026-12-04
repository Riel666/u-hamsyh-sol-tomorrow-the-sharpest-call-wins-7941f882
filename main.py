#!/usr/bin/env python3
"""One or two sentences: a Solana price call for tomorrow with a market thesis and an invalidation level.

The program writes exactly that text and nothing else to /output/entry.txt.
Standard library only, no network, deterministic.
"""

import os

TEXT = "SOL closes tomorrow between $67.50 and $69.00: it is up 2% while BTC is down 6%, so relative strength and dip-buyers defending the $65 shelf keep the bid alive; the call is wrong if SOL closes below $64.50."


def main():
    assert 1 <= len(TEXT) <= 300, len(TEXT)
    assert TEXT == TEXT.strip()
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
