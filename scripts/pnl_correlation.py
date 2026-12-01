#!/usr/bin/env python3
"""Self-correlation between two BRAIN alphas, from PnL recordsets.

BRAIN's self-correlation check compares the daily PnL of a candidate alpha with
every alpha you have already submitted (threshold 0.7). You can reproduce the
number yourself from the official API:

    GET https://api.worldquantbrain.com/alphas/{alpha_id}/recordsets/pnl

which returns JSON of the form

    {"schema": {"properties": [{"name": "date"}, {"name": "pnl"}, ...]},
     "records": [["2019-01-02", 22062.0], ...]}

Save each response to a file and run:

    python pnl_correlation.py a.json b.json
    python pnl_correlation.py a.json b.json --csv   # files are CSV: date,pnl

The script uses only the standard library and stores no credentials.

Method: cumulative PnL -> daily differences, aligned on common dates,
Pearson correlation. On my alphas this matches the platform's
`is.selfCorrelation` to within ~0.02.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import sys
from pathlib import Path


def load_series(path: Path, csv_mode: bool) -> dict[str, float]:
    """Return {iso_date: cumulative_pnl}."""
    series: dict[str, float] = {}
    if csv_mode:
        with path.open(newline="") as fh:
            for row in csv.DictReader(fh):
                series[row["date"]] = float(row["pnl"])
        return series
    payload = json.loads(path.read_text())
    cols = [p["name"] for p in payload["schema"]["properties"]]
    di, pi = cols.index("date"), cols.index("pnl")
    for rec in payload["records"]:
        series[rec[di]] = float(rec[pi])
    return series


def daily_changes(a: dict[str, float], b: dict[str, float]) -> tuple[list[float], list[float]]:
    dates = sorted(k for k in a if k in b)
    da = [a[dates[i]] - a[dates[i - 1]] for i in range(1, len(dates))]
    db = [b[dates[i]] - b[dates[i - 1]] for i in range(1, len(dates))]
    return da, db


def pearson(x: list[float], y: list[float]) -> float:
    n = len(x)
    mx, my = sum(x) / n, sum(y) / n
    sxy = sum((xi - mx) * (yi - my) for xi, yi in zip(x, y))
    sxx = sum((xi - mx) ** 2 for xi in x)
    syy = sum((yi - my) ** 2 for yi in y)
    return sxy / math.sqrt(sxx * syy)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("a", type=Path)
    ap.add_argument("b", type=Path)
    ap.add_argument("--csv", action="store_true", help="inputs are CSV with columns date,pnl")
    args = ap.parse_args()

    a = load_series(args.a, args.csv)
    b = load_series(args.b, args.csv)
    da, db = daily_changes(a, b)
    r = pearson(da, db)
    verdict = "PASS (< 0.7)" if abs(r) < 0.7 else "FAIL (>= 0.7)"
    print(f"common days: {len(da)}")
    print(f"daily-PnL correlation: {r:.3f}  -> {verdict}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
