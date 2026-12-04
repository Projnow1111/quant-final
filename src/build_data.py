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
