from pathlib import Path

import pandas as pd

project = Path(__file__).resolve().parents[1]
returns = pd.read_csv(project / "data/processed/monthly_returns.csv", index_col="Date")

if returns.shape != (192, 9) or returns.isna().any().any():
    raise ValueError("Expected 192 complete monthly returns for each of the 9 ETFs.")

summary = pd.DataFrame({
    "Months": returns.count(),
    "Annualized return (%)": ((1 + returns).prod() ** (12 / len(returns)) - 1) * 100,
    "Annualized volatility (%)": returns.std() * (12 ** 0.5) * 100,
})
summary.index.name = "ETF"

tables = project / "tables"
tables.mkdir(exist_ok=True)
summary.to_csv(tables / "etf_summary.csv", float_format="%.2f")
print(summary.round(2).to_string())
