#!/usr/bin/env python3
"""Build long-history S&P Composite total-return data for rolling returns.

Robert Shiller's public dataset provides monthly S&P Composite/S&P 500 price
and dividend data back to 1871. SPY adjusted close is used from SPY inception
onward so modern rolling windows include dividend-aware ETF returns.
"""

from __future__ import annotations

import csv
import json
import urllib.request
from datetime import datetime, timezone
from io import StringIO
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
HISTORICAL_PRICES = ROOT / "data" / "historical-prices.json"
OUTFILE = ROOT / "data" / "sp500-composite-total-return.json"
SHILLER_CSV_URL = "https://raw.githubusercontent.com/datasets/s-and-p-500/main/data/data.csv"


def fetch_text(url: str) -> str:
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0",
            "Accept": "text/csv,text/plain",
        },
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        return response.read().decode("utf-8")


def load_shiller_rows() -> list[dict]:
    csv_text = fetch_text(SHILLER_CSV_URL)
    rows = []
    for row in csv.DictReader(StringIO(csv_text)):
        price = float(row["SP500"] or 0)
        dividend = float(row["Dividend"] or 0)
        if price <= 0 or dividend <= 0:
            continue
        rows.append(
            {
                "date": row["Date"],
                "price": price,
                "dividend": dividend,
            }
        )
    return rows


def build_shiller_total_return(rows: list[dict], through_date: str) -> list[list]:
    usable = [row for row in rows if row["date"] <= through_date]
    if not usable:
        raise RuntimeError("No Shiller rows available before cutoff")

    total_return_index = 100.0
    output = [[usable[0]["date"], round(usable[0]["price"], 6), round(usable[0]["dividend"], 6), round(total_return_index, 6)]]

    for prev, current in zip(usable, usable[1:]):
        monthly_dividend = current["dividend"] / 12
        total_return_index *= (current["price"] + monthly_dividend) / prev["price"]
        output.append(
            [
                current["date"],
                round(current["price"], 6),
                round(current["dividend"], 6),
                round(total_return_index, 6),
            ]
        )

    return output


def append_spy_adjusted_close(shiller_rows: list[list]) -> list[list]:
    historical = json.loads(HISTORICAL_PRICES.read_text(encoding="utf-8"))
    spy_rows = historical["assets"]["SPY"]["rows"]
    first_spy = spy_rows[0]
    last_shiller_index = shiller_rows[-1][3]
    scale = last_shiller_index / first_spy[2]

    output = list(shiller_rows)
    for date_text, close, adjusted_close in spy_rows:
        if date_text <= shiller_rows[-1][0]:
            continue
        output.append(
            [
                date_text,
                round(float(close), 6),
                None,
                round(float(adjusted_close) * scale, 6),
            ]
        )
    return output


def main() -> None:
    shiller_raw = load_shiller_rows()
    shiller_rows = build_shiller_total_return(shiller_raw, through_date="1993-01-01")
    rows = append_spy_adjusted_close(shiller_rows)
    asset = {
        "symbol": "SP500TR",
        "name": "S&P 500 Composite Total Return",
        "currency": "USD",
        "firstSavedDate": rows[0][0],
        "latestTradingDate": rows[-1][0],
        "rowCount": len(rows),
        "columns": ["date", "price", "dividend", "totalReturnIndex"],
        "rows": rows,
    }
    data = {
        "meta": {
            "source": "Robert Shiller S&P Composite data via datasets/s-and-p-500 CSV, spliced with SPY adjusted close",
            "sourceUrl": SHILLER_CSV_URL,
            "fetchedAt": datetime.now(timezone.utc).isoformat(),
            "notes": [
                "Shiller monthly S&P Composite/S&P 500 price and dividend data is used from 1871-01 through 1993-01.",
                "Monthly total return is approximated as (current price + current annual dividend / 12) / previous price.",
                "SPY adjusted close is scaled onto the Shiller total-return index from SPY inception onward.",
                "Pre-1957 history reflects predecessor composite indexes, not the modern 500-stock S&P 500.",
            ],
        },
        "assets": {
            "SP500TR": asset,
        },
    }
    OUTFILE.write_text(json.dumps(data, separators=(",", ":")), encoding="utf-8")
    print(f"Wrote {OUTFILE}")
    print(f"{asset['symbol']}: {asset['rowCount']} rows, {asset['firstSavedDate']} to {asset['latestTradingDate']}")


if __name__ == "__main__":
    main()
