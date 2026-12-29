#!/usr/bin/env python3
"""Quick CLI summary of monthly spend vs $100 cap and progress to $1,000."""
import csv
import pathlib
from collections import defaultdict


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent.parent
    budget_file = root / "tracking" / "budget-tracker.csv"
    revenue_file = root / "tracking" / "revenue-1k-tracker.csv"

    monthly = defaultdict(float)
    with budget_file.open("r", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            monthly[row["month"]] += float(row["cost_usd"] or 0)

    print("=== BUDGET vs $100/MONTH CAP ===")
    for month, total in sorted(monthly.items()):
        diff = 100.0 - total
        flag = "OK" if diff >= 0 else "OVER CAP!"
        print(f"  {month}: ${total:6.2f} / $100.00  (Remaining: ${diff:5.2f})  [{flag}]")

    by_stream = defaultdict(float)
    total_earned = 0.0
    total_planned = 0.0
    with revenue_file.open("r", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            amt = float(row["amount_usd"] or 0)
            if row["status"].lower() in {"paid", "received", "earned"}:
                total_earned += amt
                by_stream[row["stream"]] += amt
            else:
                total_planned += amt

    print("\n=== PROGRESS TO $1,000 MILESTONE ===")
    print(f"  Earned : ${total_earned:7.2f} / $1,000.00  ({total_earned/10:.1f}%)")
    print(f"  Pending: ${total_planned:7.2f}")
    if by_stream:
        for stream, amt in sorted(by_stream.items()):
            print(f"    - {stream}: ${amt:.2f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
