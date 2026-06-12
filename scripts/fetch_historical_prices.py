#!/usr/bin/env python3
"""Fetch adjusted daily prices for historical backtests.

The calculator uses adjusted close for backtests so stock splits and dividends
are reflected in a single share-value series.
"""

from __future__ import annotations

import json
import time
import urllib.parse
import urllib.request
from datetime import date, datetime, timedelta, timezone
from pathlib import Path


SYMBOLS = {
    "SPY": "S&P 500 ETF proxy",
    "VTI": "Vanguard Total Stock Market ETF",
    "SCHD": "Schwab U.S. Dividend Equity ETF",
    "VGT": "Vanguard Information Technology ETF",
    "QQQ": "Invesco QQQ Trust",
    "XLK": "Technology Select Sector SPDR Fund",
    "XLP": "Consumer Staples Select Sector SPDR Fund",
    "XLV": "Health Care Select Sector SPDR Fund",
    "XLU": "Utilities Select Sector SPDR Fund",
    "VUG": "Vanguard Growth ETF",
    "VTV": "Vanguard Value ETF",
    "IWF": "iShares Russell 1000 Growth ETF",
    "IJG": "iShares S&P Mid-Cap 400 Growth ETF",
    "VIG": "Vanguard Dividend Appreciation ETF",
    "IJR": "iShares Core S&P Small-Cap ETF",
    "VO": "Vanguard Mid-Cap ETF",
    "VYM": "Vanguard High Dividend Yield ETF",
    "IWM": "iShares Russell 2000 ETF",
    "VB": "Vanguard Small-Cap ETF",
    "AAPL": "Apple",
    "MSFT": "Microsoft",
    "NVDA": "NVIDIA",
    "AMZN": "Amazon",
    "GOOGL": "Alphabet",
    "META": "Meta Platforms",
    "TSLA": "Tesla",
}

# Request the full Yahoo Finance history. Symbols return rows from their first
# available trading date, which can differ from the requested epoch.
PERIOD1 = 0
REQUEST_START_DATE = "1970-01-01"
END_DATE = (date.today() + timedelta(days=1)).strftime("%Y-%m-%d")
OUTFILE = Path(__file__).resolve().parents[1] / "data" / "historical-prices.json"


def unix_seconds(date_text: str) -> int:
    dt = datetime.strptime(date_text, "%Y-%m-%d").replace(tzinfo=timezone.utc)
    return int(dt.timestamp())


def fetch_symbol(symbol: str) -> dict:
    params = {
        "period1": PERIOD1,
        "period2": unix_seconds(END_DATE),
        "interval": "1d",
        "events": "history|div|split",
        "includeAdjustedClose": "true",
    }
    url = f"https://query2.finance.yahoo.com/v8/finance/chart/{symbol}?{urllib.parse.urlencode(params)}"
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0",
            "Accept": "application/json",
        },
    )

    last_error: Exception | None = None
    for attempt in range(4):
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                payload = json.loads(response.read().decode("utf-8"))
            result = payload["chart"]["result"][0]
            meta = result["meta"]
            quote = result["indicators"]["quote"][0]
            adjclose = result["indicators"]["adjclose"][0]["adjclose"]
            timestamps = result["timestamp"]
            rows = []

            for idx, ts in enumerate(timestamps):
                close = quote["close"][idx]
                adjusted = adjclose[idx]
                if close is None or adjusted is None:
                    continue
                rows.append(
                    [
                        datetime.fromtimestamp(ts, tz=timezone.utc).strftime("%Y-%m-%d"),
                        round(float(close), 6),
                        round(float(adjusted), 6),
                    ]
                )

            if not rows:
                raise RuntimeError(f"{symbol} returned no usable rows")

            return {
                "symbol": symbol,
                "name": SYMBOLS[symbol],
                "currency": meta.get("currency", "USD"),
                "firstTradeDate": meta.get("firstTradeDate"),
                "firstSavedDate": rows[0][0],
                "latestTradingDate": rows[-1][0],
                "rowCount": len(rows),
                "columns": ["date", "close", "adjustedClose"],
                "rows": rows,
            }
        except Exception as error:  # noqa: BLE001 - retry all network/parsing failures.
            last_error = error
            time.sleep(1.5 * (attempt + 1))

    raise RuntimeError(f"Failed to fetch {symbol}: {last_error}")


def main() -> None:
    OUTFILE.parent.mkdir(parents=True, exist_ok=True)
    data = {
        "meta": {
            "source": "Yahoo Finance chart API",
            "fetchedAt": datetime.now(timezone.utc).isoformat(),
            "requestedStartDate": REQUEST_START_DATE,
            "period1": PERIOD1,
            "endDateExclusive": END_DATE,
            "symbols": list(SYMBOLS.keys()),
            "notes": [
                "SPY is used as the S&P 500 proxy.",
                "Rows are saved from each asset's first available Yahoo Finance trading date.",
                "Backtests should use adjustedClose for split/dividend-aware calculations.",
                "Assets have different inception dates because they became publicly traded at different times.",
            ],
        },
        "assets": {},
    }

    for symbol in SYMBOLS:
        print(f"Fetching {symbol}...")
        data["assets"][symbol] = fetch_symbol(symbol)

    OUTFILE.write_text(json.dumps(data, separators=(",", ":")), encoding="utf-8")
    print(f"Wrote {OUTFILE}")
    for symbol, asset in data["assets"].items():
        print(f"{symbol}: {asset['rowCount']} rows, latest {asset['latestTradingDate']}")


if __name__ == "__main__":
    main()
