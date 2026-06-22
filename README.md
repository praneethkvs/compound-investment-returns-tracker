# Compound Investment Returns Tracker

A standalone, browser-based investment return calculator with five modes:

- **Projected returns**: forward-looking compound-interest projections with lump sum, recurring contributions, inflation adjustment, optional inflation-linked contribution raises, contribution timing, and animated contribution-versus-gain charts.
- **Historical backtests**: real historical performance for SPY, selected ETFs, and Magnificent 7 stocks, with both lump sum and monthly DCA strategies. Monthly DCA uses money-weighted annual return / XIRR for the strategy return metric.
- **Rolling returns**: selectable ticker rolling-return analysis, defaulting to an SPY-labeled long-history S&P 500 proxy, with a rolling CAGR chart, single-click period deep dive, and individual-year return chart.
- **Period deep dives**: inspect a selected ticker and period with initial investment, monthly or annual contributions, an investment-growth chart, and annual-return bars.
- **Compare assets**: normalized return comparisons across 2 to 4 selected ETFs or Mag 7 stocks, with lump sum and monthly DCA strategies. Monthly DCA uses XIRR-style money-weighted return where timing matters.

The calculator is designed around editable hero text. Numerical fields in the hero can be typed into, changed with the arrow keys, or adjusted with the mouse/trackpad wheel. The inputs use subtle hover/focus styling instead of floating instructional bubbles, so the hero sentence stays unobstructed.

Projected mode includes an **Inflation adjustment** hero toggle and a dependent **Raise contributions** toggle. Inflation adjustment discounts projected ending values by the selected inflation rate while keeping contributed dollars as actual cash paid in, so return multiple reflects inflation-adjusted outcome divided by nominal contributed capital. When inflation adjustment is turned on, Raise contributions turns on by default and future recurring contributions grow by the inflation rate; when inflation adjustment is turned off, Raise contributions is forced off and disabled. The inflation rate is editable in the hero card or with the inflation slider.

Projected compounding defaults to the contribution interval: monthly contributions use monthly compounding, while yearly contributions use annual compounding.

The default UI theme is light mode. A compact icon-only theme toggle remains in the header for dark mode.

The page includes a methodology/trust section and a professional footer with the production logo, source notes, data freshness, methodology links, repository link, and financial-disclaimer language.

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

## Deployment

The app deploys as a static Vercel project. `index.html` sends root traffic to the calculator, while `vercel.json` enables clean URLs and sets a short cache header for JSON data files.

Preview deploy:

```bash
npx vercel deploy
```

Production deploy:

```bash
npx vercel deploy --prod
```

## Project Files

```text
index.html                              # Root entry point that opens the calculator
investment-calculator.html              # Main standalone app
assets/compound-logo.svg                # Production logo and favicon
assets/compound-logo-mark.svg           # Logo concept/export asset
assets/compound-logo-concepts.svg       # Generated logo concept sheet
assets/compound-logo-grid-variations.svg # Generated logo variation sheet
data/historical-prices.json             # Yahoo Finance adjusted-close history
data/sp500-composite-total-return.json  # Long-history S&P 500 total-return series
scripts/fetch_historical_prices.py      # Refreshes historical asset prices
scripts/fetch_sp500_composite_returns.py # Builds long-history rolling return data
vercel.json                            # Static deployment config
.vercelignore                          # Files ignored by Vercel uploads
```

## Included Assets

Historical backtests currently include:

| Symbol | User-facing name | First saved date | Latest saved date | Rows |
| --- | --- | ---: | ---: | ---: |
| SPY | S&P 500 ETF proxy | 1993-01-29 | 2026-06-11 | 8,399 |
| VTI | Vanguard Total Stock Market ETF | 2001-06-15 | 2026-06-11 | 6,284 |
| SCHD | Schwab U.S. Dividend Equity ETF | 2011-10-20 | 2026-06-11 | 3,681 |
| VGT | Vanguard Information Technology ETF | 2004-01-30 | 2026-06-11 | 5,627 |
| QQQ | Invesco QQQ Trust | 1999-03-10 | 2026-06-11 | 6,857 |
| XLK | Technology Select Sector SPDR Fund | 1998-12-22 | 2026-06-11 | 6,909 |
| XLP | Consumer Staples Select Sector SPDR Fund | 1998-12-22 | 2026-06-11 | 6,909 |
| XLV | Health Care Select Sector SPDR Fund | 1998-12-22 | 2026-06-11 | 6,909 |
| XLU | Utilities Select Sector SPDR Fund | 1998-12-22 | 2026-06-11 | 6,909 |
| VUG | Vanguard Growth ETF | 2004-01-30 | 2026-06-11 | 5,627 |
| VTV | Vanguard Value ETF | 2004-01-30 | 2026-06-11 | 5,627 |
| IWF | iShares Russell 1000 Growth ETF | 2000-05-26 | 2026-06-11 | 6,549 |
| IJG | iShares S&P Mid-Cap 400 Growth ETF | 1990-12-31 | 2018-01-30 | 6,138 |
| VIG | Vanguard Dividend Appreciation ETF | 2006-05-02 | 2026-06-11 | 5,060 |
| IJR | iShares Core S&P Small-Cap ETF | 2000-05-26 | 2026-06-11 | 6,549 |
| VO | Vanguard Mid-Cap ETF | 2004-01-30 | 2026-06-11 | 5,627 |
| VYM | Vanguard High Dividend Yield ETF | 2006-11-16 | 2026-06-11 | 4,921 |
| IWM | iShares Russell 2000 ETF | 2000-05-26 | 2026-06-11 | 6,549 |
| VB | Vanguard Small-Cap ETF | 2004-01-30 | 2026-06-11 | 5,627 |
| AAPL | Apple | 1980-12-12 | 2026-06-11 | 11,466 |
| MSFT | Microsoft | 1986-03-13 | 2026-06-11 | 10,140 |
| NVDA | NVIDIA | 1999-01-22 | 2026-06-11 | 6,889 |
| AMZN | Amazon | 1997-05-15 | 2026-06-11 | 7,314 |
| GOOGL | Alphabet | 2004-08-19 | 2026-06-11 | 5,488 |
| META | Meta Platforms | 2012-05-18 | 2026-06-11 | 3,536 |
| TSLA | Tesla | 2010-06-29 | 2026-06-11 | 4,013 |

SPY is used as the S&P 500 proxy for historical backtests.

Note: Yahoo Finance currently returns saved `IJG` adjusted-close rows only through 2018-01-30, so comparison and backtest flows may flag or cap that asset when a later full-period comparison is requested.

## Interaction Model

The primary inputs live directly inside the hero sentence for each mode:

| Mode | Hero inputs |
| --- | --- |
| Projected | Initial investment, investment period, additional contribution with month/year interval, annual return |
| Historical Backtest | Lump sum/monthly strategy, investment amount, asset, start year |
| Rolling Returns | Rolling window length, ticker |
| Period Deep Dive | Initial investment, start year, end year, monthly/yearly contribution, ticker |
| Compare Assets | Initial investment, start year, end year, lump sum/monthly DCA strategy, selected assets |

Hero numerical inputs support:

- Typing exact values.
- Arrow up/down stepping while the input is focused.
- Mouse wheel or trackpad scrolling over the input.
- Shift + arrow/wheel for larger jumps where useful.

Current hero step sizes:

| Field type | Step | Limit |
| --- | ---: | --- |
| Projected initial investment | $5,000 | $0 to $10,000,000 |
| Projected additional contribution | $100 | $0 to $100,000 |
| Historical investment amount | $5,000 lump sum / $100 monthly DCA | $1 to $1,000,000 |
| Period investment amount | $5,000 | $1 to $1,000,000 |
| Period monthly contribution | $100 | $0 to $100,000 |
| Compare initial investment | $5,000 lump sum / $100 monthly DCA | $1 to $1,000,000 |
| Compare monthly contribution | $100 | $0 to $100,000 |
| Projected years | 1 year | 1 to 50 years |
| Historical start year | 1 year | Available asset history |
| Rolling window | 1 year | 1 to 30 years |
| Period start/end years | 1 year | Available S&P 500 Composite history |
| Compare start/end years | 1 year | Common available asset history |
| Annual return rate | 0.1% | 0% to 20% |

## Responsive UX

Desktop uses a pill-style mode switcher across the top of the hero. At wide viewports, the hero uses a side-by-side workspace: editable inputs, result, and metric cards on the left; chart output on the right. Period Deep Dive, Compare Assets, and Rolling Returns use two stacked chart cards on desktop. Mode help appears as a small desktop-only help card near the header, away from the editable hero text.

Mobile uses a single pill-style mode dropdown instead of a horizontally scrolling tab list. This keeps the calculator mode control inside the viewport and reduces hero clutter on narrow screens.

The app also adjusts hero typography, chart width, metric-card grids, trust cards, and footer layout at mobile widths to avoid page-level horizontal overflow.

## Trust And Footer

The app has two trust surfaces:

- A **Methodology and trust** section after the calculator controls, covering sources, assumptions, inflation, formulas, limitations, and disclaimer.
- A footer summarizing the product purpose, sources, saved-through date, methodology/disclaimer review date, GitHub repository, and maker attribution.

Footer links include:

- Calculator
- Methodology
- GitHub
- Not Financial Advice

## Compare Assets Mode

Compare Assets uses the same Yahoo Finance adjusted-close dataset as Historical Backtest.

Supported comparison assets:

```text
SPY, VTI, SCHD, VGT, QQQ, XLK, XLP, XLV, XLU, VUG, VTV, IWF, IJG, VIG, IJR, VO, VYM, IWM, VB, AAPL, MSFT, NVDA, AMZN, GOOGL, META, TSLA
```

Default selected assets:

```text
SPY, VTI, QQQ
```

Selection rules:

- Choose at least 2 and at most 4 assets.
- ETF pills appear first, followed by Mag 7 stock pills.
- Clicking a selected asset removes it unless only 2 assets remain.
- Clicking an unselected asset adds it unless 4 assets are already selected.
- When 4 assets are selected, the remaining unselected pills stay visible but disabled.

Full-period comparison rule:

- Compare mode is apples-to-apples by default.
- The app computes the earliest clean full-year start shared by the selected assets.
- If the selected start year is earlier than that common start, incomplete assets are flagged and excluded from the winner, cards, and charts until the user resolves the warning.
- The warning offers two actions: use the common start year, or remove unavailable assets.

Compare calculation rules:

- Start date: first trading day on or after January 1 of the selected start year.
- End date: latest saved trading day within the selected end year.
- Lump sum: buy once at the start date.
- Monthly DCA: buy the initial amount at the start date, then buy monthly on the first available trading day on or after each monthly buy date.
- Winner ranking is based on final portfolio value.
- Each asset card shows final value, total return, CAGR, best calendar year, worst calendar year, and rank.

Compare charts:

- Main chart: normalized growth of the same starting dollars, one line per selected eligible asset.
- Main tooltip: shows all selected eligible assets at the hovered year, sorted by portfolio value.
- Annual chart: grouped bars on desktop by default; heatmap on mobile by default. Positive returns are above 0%, negative returns below 0%.
- The annual chart uses calendar-year adjusted-close asset returns so annual return comparison stays asset-to-asset comparable even when the portfolio strategy is monthly DCA.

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

## Rolling Returns

Rolling Returns defaults to **SPY**, but that option intentionally uses the long-history S&P 500 Composite total-return proxy rather than only the SPY ETF's 1993-forward trading history. This gives the default rolling-return view the full 1871-forward S&P history while keeping SPY as the familiar user-facing S&P 500 selection.

The other Rolling Returns ticker options use their saved Yahoo Finance adjusted-close rows:

```text
SPY, VTI, SCHD, VGT, QQQ, XLK, XLP, XLV, XLU, VUG, VTV, IWF, IJG, VIG, IJR, VO, VYM, IWM, VB, AAPL, MSFT, NVDA, AMZN, GOOGL, META, TSLA
```

For those ETF and stock tickers, rolling windows use the saved Yahoo Finance adjusted-close rows in:

```text
data/historical-prices.json
```

Unsupported long windows are disabled when the selected non-SPY asset does not have enough saved history.

The long-history S&P 500 Composite dataset powers the default SPY rolling-return view and **Period Deep Dive**:

```text
data/sp500-composite-total-return.json
```

The file contains:

| Symbol | User-facing name | First saved date | Latest saved date | Rows |
| --- | --- | ---: | ---: | ---: |
| SP500TR | S&P 500 Composite Total Return | 1871-01-01 | 2026-06-11 | 9,864 |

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

Rolling windows are measured from the first available trading day on or after January 1 of the start year to the first available trading day on or after January 1 of the end boundary year. The visible chart label shows the included calendar years; for example, a 10-year window displays as `1999-2008`, while the tooltip clarifies that it was measured from January 1999 to January 2009.

Clicking a rolling-return bar opens **Period Deep Dive** with that window pre-populated. Rolling Returns also shows individual calendar-year return bars below the rolling-window chart.

The deep dive then shows:

- Ending value for a starting investment plus optional monthly or annual contributions.
- An investment-growth area chart.
- Individual yearly return bars for the selected period, with positive years above the 0% axis and negative years below it.

Important caveats:

- Pre-1957 history reflects predecessor S&P Composite-style indexes, not the modern 500-stock S&P 500.
- Shiller's dividend data is monthly/interpolated and is used here to approximate reinvested-dividend total return.
- From SPY inception onward, the file splices in SPY adjusted close scaled onto the Shiller total-return index so modern rolling windows remain dividend-aware through the latest saved ETF data.
- The SPY option in Rolling Returns and Period Deep Dive use this long-history dataset. Other Rolling Returns tickers and Historical Backtest use Yahoo Finance adjusted-close data.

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

## Methodology, Assumptions, And Disclaimer

Core formulas:

```text
lump sum shares = investment / adjusted close on start date
ending value = shares * adjusted close on end date
total return = ending value / invested capital - 1
CAGR = (ending value / invested capital) ^ (1 / years) - 1
money-weighted return / XIRR = annual discount rate that sets timed DCA cash flows and ending value to zero
inflation-adjusted value = nominal value / (1 + inflation rate) ^ years
inflation-raised contribution for year n = base annual contribution * (1 + inflation rate) ^ n
```

Assumptions and limitations:

- Adjusted close is used to reflect splits, dividends, and corporate actions.
- Taxes, fees, bid/ask spreads, slippage, account restrictions, and behavioral timing decisions are excluded.
- DCA buys use the first available trading day on or after each scheduled buy date.
- Inflation adjustment and contribution growth in Projected mode are user-provided assumptions, not CPI forecasts.
- Raise contributions is only available when Inflation adjustment is on; turning Inflation adjustment off also turns Raise contributions off.
- Historical data may lag the current date by the latest completed trading day and may vary by source or symbol history.
- Past performance does not predict future returns.

Disclaimer:

This calculator is for education and scenario analysis only. It is not financial, investment, tax, or legal advice, and it is not a recommendation to buy, sell, or hold any security.

## Refreshing Data

Refresh historical prices:

```bash
python3 scripts/fetch_historical_prices.py
```

Refresh the long-history S&P 500 rolling return dataset after historical prices are current:

```bash
python3 scripts/fetch_sp500_composite_returns.py
```

The current saved historical price data was fetched at:

```text
2026-06-12T02:48:14.339834+00:00
```

The current saved long-history rolling-return data was fetched at:

```text
2026-06-12T02:50:24.563223+00:00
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
