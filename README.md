# BMGT347 Multi-Asset Allocation and Portfolio Construction

We study whether diversification reduces risk for a U.S.-concentrated investor
and whether optimized portfolios improve on simple allocations after trading costs.

## ETF data

We use Yahoo Finance adjusted closing prices for SPY, EFA, EEM, IEF, TLT,
LQD, HYG, GLD, and DBC. We take the last trading day's price each month and
calculate the return as the current month's price divided by the prior month's
price, minus one. December 2009 supplies the starting price for January 2010.

The sample contains 192 monthly returns per ETF from January 2010 through
December 2025. Returns in the data file are decimals, so 0.02 means 2%.

## Reproduce the results

Run these commands from the repository root:

    python -m pip install -r requirements.txt
    python src/build_data.py
    python src/summarize_etfs.py

## Outputs

- `data/raw/daily_adjusted_prices.csv` contains daily adjusted closing prices.
- `data/processed/monthly_returns.csv` is the input for the portfolio backtests.
- `tables/etf_summary.csv` reports each ETF's observation count, compound
  annual growth rate, and annualized volatility. Both statistics are percentages.

## Validation

We recalculated SPY's January 2010 return using the adjusted closing prices
for December 31, 2009 and January 29, 2010. The result was −3.6343%,
matching the first SPY return in the processed file.