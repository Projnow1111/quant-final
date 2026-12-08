from pathlib import Path
import pandas as pd
import numpy as np

project = Path(__file__).resolve().parents[1]

returns = pd.read_csv(
    project / "data/processed/monthly_returns.csv",
    index_col="Date",
    parse_dates=True
)

# Calculate correlation matrix
correlation = returns.corr()

# Calculate annualized covariance matrix
covariance = returns.cov() * 12

# Calculate correlation with the U.S. equity benchmark
spy_correlation = correlation["SPY"].sort_values(
    ascending=False
)

# Create output directory
tables = project / "tables"
tables.mkdir(exist_ok=True)

# Save results
correlation.to_csv(
    tables / "correlation_matrix.csv"
)

covariance.to_csv(
    tables / "covariance_matrix.csv"
)

print("\nCorrelation Matrix:")
print(correlation.round(3))

print("\nAnnualized Covariance Matrix:")
print(covariance.round(4))

print("\nCorrelation with SPY:")
print(spy_correlation.round(3))
