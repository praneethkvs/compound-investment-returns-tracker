# Compound Investment Returns Tracker

A standalone, browser-based investment return calculator with three modes:

- **Projected returns**: forward-looking compound-interest projections with lump sum, monthly contributions, inflation adjustment, contribution timing, and animated contribution-versus-gain charts.
- **Historical backtests**: real historical performance for SPY and Magnificent 7 stocks, with both lump sum and monthly DCA strategies.
- **Rolling returns**: long-history S&P 500 rolling return analysis, including rolling CAGR charts, total-return windows, and a return distribution view.

Repository:

```text
git@github.com:praneethkvs/compound-investment-returns-tracker.git
```

## Quick Start

This is a static HTML app. Serve the folder locally so the browser can load the JSON data files:

```bash
python3 -m http.server 4173
```

Then open:

```text
http://127.0.0.1:4173/investment-calculator.html
```

## Project Files

```text
investment-calculator.html              # Main standalone app
data/historical-prices.json             # Yahoo Finance adjusted-close history
data/sp500-composite-total-return.json  # Long-history S&P 500 total-return series
scripts/fetch_historical_prices.py      # Refreshes historical asset prices
scripts/fetch_sp500_composite_returns.py # Builds long-history rolling return data
```

## Included Assets

Historical backtests currently include:

| Symbol | User-facing name | First saved date | Latest saved date | Rows |
| --- | --- | ---: | ---: | ---: |
| SPY | S&P 500 ETF proxy | 1993-01-29 | 2026-06-05 | 8,395 |
| AAPL | Apple | 1980-12-12 | 2026-06-05 | 11,462 |
| MSFT | Microsoft | 1986-03-13 | 2026-06-05 | 10,136 |
| NVDA | NVIDIA | 1999-01-22 | 2026-06-05 | 6,885 |
| AMZN | Amazon | 1997-05-15 | 2026-06-05 | 7,310 |
| GOOGL | Alphabet | 2004-08-19 | 2026-06-05 | 5,484 |
| META | Meta Platforms | 2012-05-18 | 2026-06-05 | 3,532 |
| TSLA | Tesla | 2010-06-29 | 2026-06-05 | 4,009 |

SPY is used as the S&P 500 proxy for historical backtests.

## Historical Price Data

Historical prices are fetched from the Yahoo Finance chart API:

```text
https://query2.finance.yahoo.com/v8/finance/chart/{SYMBOL}
```

The refresh script calls that endpoint with:

```text
period1=0
interval=1d
events=history|div|split
includeAdjustedClose=true
```

`period1=0` requests the earliest available history. Each symbol returns rows from its own first available Yahoo Finance trading date.

Saved file:

```text
data/historical-prices.json
```

Refresh script:

```text
scripts/fetch_historical_prices.py
```

## Long-History S&P 500 Rolling Returns

Rolling Returns uses:

```text
data/sp500-composite-total-return.json
```

The file contains:

| Symbol | User-facing name | First saved date | Latest saved date | Rows |
| --- | --- | ---: | ---: | ---: |
| SP500TR | S&P 500 Composite Total Return | 1871-01-01 | 2026-06-05 | 9,860 |

The long-history source is Robert Shiller's public S&P Composite/S&P 500 monthly data, via the maintained CSV mirror from `datasets/s-and-p-500`:

```text
https://raw.githubusercontent.com/datasets/s-and-p-500/main/data/data.csv
```

Source/project pages:

```text
https://www.econ.yale.edu/~shiller/data.htm
https://github.com/datasets/s-and-p-500
```

For rolling returns, the app builds a nominal total-return index:

```text
monthly total return = (current price + current annual dividend / 12) / previous price
```

Important caveats:

- Pre-1957 history reflects predecessor S&P Composite-style indexes, not the modern 500-stock S&P 500.
- Shiller's dividend data is monthly/interpolated and is used here to approximate reinvested-dividend total return.
- From SPY inception onward, the file splices in SPY adjusted close scaled onto the Shiller total-return index so modern rolling windows remain dividend-aware through the latest saved ETF data.
- This long-history dataset is used only for Rolling Returns. Historical asset backtests use Yahoo Finance adjusted-close data.

## Why Adjusted Close

Backtests use `adjustedClose`, not plain `close`.

Adjusted close reflects splits, dividends, and other corporate actions in one continuous price series. This keeps lump sum and DCA calculations from overstating or understating historical returns.

## Backtest Calculation Rules

For lump sum:

```text
shares = initial investment / adjusted close on start date
ending value = shares * adjusted close on end date
```

For monthly DCA:

```text
buy shares each month using the first trading day on or after the monthly buy date
ending value = total shares * adjusted close on end date
```

If the selected start date is not a trading day, the app uses the first available trading day after it.

If the selected asset was not public yet, the app uses the first saved trading date and shows that date in the UI.

## Refreshing Data

Refresh historical prices:

```bash
python3 scripts/fetch_historical_prices.py
```

Refresh the long-history S&P 500 rolling return dataset after historical prices are current:

```bash
python3 scripts/fetch_sp500_composite_returns.py
```

The current saved data was fetched at:

```text
2026-06-08T01:17:30.661406+00:00
```

## Validation

Quick local checks:

```bash
python3 -m py_compile scripts/fetch_historical_prices.py scripts/fetch_sp500_composite_returns.py
node -e "const fs=require('fs'); for (const f of ['data/historical-prices.json','data/sp500-composite-total-return.json']) JSON.parse(fs.readFileSync(f,'utf8')); console.log('data ok')"
```

## Notes

- The Yahoo Finance endpoint may rate-limit some clients. The script uses Python `urllib` with a browser-like user agent and retries transient failures.
- The dataset is intended for client-side calculator/backtest UX, not audited investment reporting.
- Market data availability may lag the current calendar date by the most recent completed trading day.
