"""Build monthly ETF returns for the BMGT347 portfolio project."""
TICKERS = ["SPY", "EFA", "EEM", "IEF", "TLT", "LQD", "HYG", "GLD", "DBC"]
from pathlib import Path

import yfinance as yf

# December 2009 gives us the starting price for January 2010's return.
prices = yf.download(
    TICKERS,
    start="2009-12-01",
    end="2026-01-01",
    auto_adjust=False,
    progress=False,
)["Adj Close"].reindex(columns=TICKERS)

missing = prices.columns[prices.count() == 0].tolist()
if missing:
    raise ValueError(f"No prices downloaded for: {missing}")

project_folder = Path(__file__).resolve().parents[1]
output_folder = project_folder / "data" / "raw"
output_folder.mkdir(parents=True, exist_ok=True)
prices.to_csv(output_folder / "daily_adjusted_prices.csv")


# Select the final trading day's prices for each month.
prices = prices.sort_index()
month = prices.index.to_period("M")
month_end_prices = prices.groupby(month).tail(1)

# December 2009 supplies the starting price for January 2010.
if len(month_end_prices) != 193 or month_end_prices.isna().any().any():
    raise ValueError("Expected 193 complete month-end prices for all nine ETFs.")

monthly_returns = month_end_prices.pct_change(fill_method=None).iloc[1:]

processed_folder = project_folder / "data" / "processed"
processed_folder.mkdir(parents=True, exist_ok=True)
monthly_returns.to_csv(processed_folder / "monthly_returns.csv", index_label="Date")
print(f"Saved {len(monthly_returns)} months of returns for {len(TICKERS)} ETFs.")
