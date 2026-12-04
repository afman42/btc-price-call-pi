#!/usr/bin/env python3
"""make.fun entry: Bitcoin price forecast for 21:00 WIB / 14:00 UTC on 5 Dec 2026."""
import os

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
TEXT = (
    "$43,900 at 21:00 WIB: the $50,000 break forced selling into thin weekend books on "
    "~$90B turnover, down 14.9% in a day and ~-10% in <6h; a measured leg from "
    "$53,521 through $51k, $49k to the $43k round number lands at 14:00 UTC. "
    "A reclaim of $47,800 flips bullish."
)


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    # Hard gate: keep text between 1 and 280 characters.
    assert 1 <= len(TEXT) <= 280, "forecast text length out of range"
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
