#!/usr/bin/env python3
"""Writes the Christmas Day 2026 Bitcoin price-call entry to /output/entry.txt.

Deterministic, standard library only, no network access.
"""

import os

ENTRY = (
    "Bitcoin has crashed, not drifted. BTC trades near $47,800 after an 8.6% bounce, "
    "but the week is still down 23%, the steepest weekly fall since June 2022, with "
    "Saturday's $40,800 low the weakest since January 2024. The flush was forced "
    "selling: US spot ETF outflows hit $1.799bn in the week to 4 December, the "
    "second-largest on record, BlackRock's IBIT losing $1.54bn, while derivatives "
    "open interest fell $3.65bn to $14.49bn, its lowest since December 2024. With "
    "leverage flushed and 12m+ coins at a loss (Glassnode), the next move hinges on "
    "spot flows: if ETF selling exhausts after this week's FOMC decision, clean "
    "positioning supports a rebound into Christmas. Call: $52,000 on Christmas Day, "
    "range $45,000-$58,000, 55% confidence. Wrong if ETF outflows persist or BTC "
    "breaks below $40,800."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
