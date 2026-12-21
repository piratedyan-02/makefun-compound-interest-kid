#!/usr/bin/env python3
"""One text entry of at most 120 words (82 words, 422 characters) explaining compound interest to a ten-year-old with a concrete savings-jar example, written deterministically to `/output/entry.txt`:
Entry for the make.fun bounty **"Explain compound interest to a ten-year-old"** (pot $3.51, https://make.fun/bounty/u-kin-explain-compound-interest-to-a-ten-year-old-34068dd1), by @piratedyan-02. Closes Dec 22 14:55 WIB. Entry fee $0.60, 4 paid places. Fixed and deterministic.
"""
import os
from pathlib import Path
TEXT = 'Put $10 in a savings jar, and say the bank adds $1 after a year for leaving it there. Now you have $11. Here is the clever part: next year the bank pays you on all $11, not just your first $10. Even the extra $1 starts earning its own little coins. Year after year, your money makes money, and that new money makes more money. Like a snowball rolling downhill, it grows faster as it gets bigger. That is compound interest.'
def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")
if __name__ == "__main__":
    main()
