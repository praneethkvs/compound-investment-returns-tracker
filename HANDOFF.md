# Project Handoff

## Goal
Build and refine a polished browser-based investment return calculator with projected returns, historical backtests, rolling returns, period deep dives, compare-assets mode, saved market data, trust scaffolding, responsive UX, and deployment readiness.

## Current State
- The app is a static HTML calculator served from `/Users/praneethmini/Documents/codex_projects/compound`.
- Main local URL: `http://127.0.0.1:4173/investment-calculator.html`.
- A local dev server is currently listening on port `4173` as `python3 -m http.server` with PID `66913`.
- Latest pushed commit before this handoff: `8247ccc Expand ETF data and refine calculator UX` on `main`.
- README was updated after that commit to document the latest input-hint and mode-help behavior plus refreshed data timestamps.
- `HANDOFF.md` is newly created by this handoff.
- `.README.md.swp` is an untracked local editor swap file and has been intentionally left untouched.

## Important Files
- `/Users/praneethmini/Documents/codex_projects/compound/investment-calculator.html`: Main standalone app, UI, calculations, chart rendering, responsive behavior.
- `/Users/praneethmini/Documents/codex_projects/compound/README.md`: Project documentation, data sources, modes, interaction model, validation notes.
- `/Users/praneethmini/Documents/codex_projects/compound/HANDOFF.md`: This project handoff.
- `/Users/praneethmini/Documents/codex_projects/compound/data/historical-prices.json`: Yahoo Finance adjusted-close dataset for ETFs and Mag 7 stocks.
- `/Users/praneethmini/Documents/codex_projects/compound/data/sp500-composite-total-return.json`: Long-history S&P 500 total-return proxy from Shiller-style data spliced with SPY adjusted close.
- `/Users/praneethmini/Documents/codex_projects/compound/scripts/fetch_historical_prices.py`: Fetches historical adjusted-close data.
- `/Users/praneethmini/Documents/codex_projects/compound/scripts/fetch_sp500_composite_returns.py`: Builds the long-history S&P 500 total-return dataset.
- `/Users/praneethmini/Documents/codex_projects/compound/index.html`: Static root entry point.
- `/Users/praneethmini/Documents/codex_projects/compound/vercel.json`: Vercel static deployment config.

## Changes Made
- Added Compare Assets mode with 2 to 4 selectable assets, lump sum/monthly DCA, common-start warnings, multi-line growth chart, annual return bars/heatmap, and selector dropdowns.
- Added data and selector support for `VTI`, `SCHD`, `VGT`, `QQQ`, `XLK`, `XLP`, `XLV`, `XLU`, `VUG`, `VTV`, `IWF`, `IJG`, `VIG`, `IJR`, `VO`, `VYM`, `IWM`, `VB`, and Mag 7 stocks.
- Refreshed `data/historical-prices.json` from Yahoo Finance adjusted-close data through 2026-06-11 for most assets. `IJG` currently only has saved Yahoo rows through 2018-01-30.
- Refreshed `data/sp500-composite-total-return.json` through 2026-06-11.
- Made SPY Rolling Returns use the full long-history S&P 500 composite proxy by default instead of only SPY's 1993-forward ETF history.
- Added Period Deep Dive mode with investment growth and annual return charts.
- Added trust/methodology/disclaimer sections and a professional footer.
- Set the default theme to light mode and kept a compact icon-only theme toggle.
- Reworked mobile behavior so the mode control becomes a dropdown.
- Removed the header CTA and top nav links at the user's request.
- Removed floating input hover tooltips while preserving wheel, arrow-key, and mobile scrub stepping.
- Moved mode-tab help away from the hero sentence into a desktop-only header-area help card; mobile suppresses mode tooltips.
- Capped ticker/asset dropdown height and made dropdown menus scrollable.
- Added cache-busting behavior for local JSON fetches via `fetch(..., { cache: 'no-store' })`.
- Collapsed the `Adjust parameters` scroll hint after the user scrolls so it no longer behaves like a placeholder.

## Commands / Verification
- `python3 scripts/fetch_historical_prices.py`: fetched and saved expanded historical asset data.
- `python3 scripts/fetch_sp500_composite_returns.py`: rebuilt long-history S&P 500 total-return data.
- `python3 -m json.tool data/historical-prices.json >/tmp/historical-check.json`: passed.
- `python3 -m json.tool data/sp500-composite-total-return.json >/tmp/sp500-check.json`: passed.
- `perl -0ne 'while (/<script>(.*?)<\/script>/sg) { print $1, "\n" }' investment-calculator.html > /tmp/investment-calculator-inline.js && node --check /tmp/investment-calculator-inline.js`: passed after recent edits.
- `git diff --check`: passed after recent edits.
- `curl -s -o /tmp/compound-tooltip-check.html -w '%{http_code}\n' 'http://127.0.0.1:4173/investment-calculator.html?tooltipfix=1'`: returned `200`.
- In-app browser checks confirmed:
  - Compare mode rendered all newly added ETF options.
  - The scroll hint hides/collapses after scrolling.
  - Input hover no longer shows the removed stepper tooltip.
  - Desktop mode tooltip no longer overlaps the hero sentence.
  - Mobile uses the mode dropdown and suppresses mode tooltip help.

## Open Questions
- Whether to add useful second charts to Projected, Historical Backtest, and Rolling Returns so the first three modes do not feel visually sparse compared with Period Deep Dive and Compare Assets.
- Suggested direction already discussed:
  - Projected: add a compact yearly contribution/gain breakdown chart.
  - Historical Backtest: add calendar-year return bars.
  - Rolling Returns: move the return distribution histogram higher, directly below the rolling chart.
- Whether the mode switch should stay in the hero or have a compact sticky header version after scroll. Current recommendation is to keep it in the hero and optionally add a compact sticky version later.
- `IJG` data from Yahoo appears stale through 2018-01-30; decide whether to keep it, replace with another ticker, or add clearer UI flagging.

## Next Steps
1. Run one full local visual pass after the README and handoff updates.
2. Commit and push `README.md` and `HANDOFF.md` if the user wants the documentation/handoff saved to GitHub.
3. Decide on the second-chart plan for the first three modes.
4. If proceeding with the second-chart plan, implement in this order: Historical annual returns, Rolling distribution relocation, Projected yearly breakdown.
5. Re-run validation after any implementation: inline JS syntax, JSON parse checks, `git diff --check`, and in-app browser desktop/mobile spot checks.

## Notes For Codex
- Prefer `apply_patch` for manual file edits.
- Do not touch or delete `.README.md.swp` unless the user explicitly asks.
- The user likes direct visual iteration in the in-app browser and gives screenshot annotations.
- Keep the app visually polished, modern, and dense enough to avoid empty hero space, but do not add decorative filler.
- For UI choices, prioritize financial-tool clarity and trust: methodology, source transparency, no misleading comparisons, and clean mobile behavior.
- When fetching data, use the existing scripts and document source/date changes in `README.md`.
