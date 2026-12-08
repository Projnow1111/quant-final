from pathlib import Path
import numpy as np
import pandas as pd
import portfolio_analysis as pa

# ----------------------------------------
# 1. PROJECT SETTINGS
# ----------------------------------------

project = Path(__file__).resolve().parents[1]

tables = project / "tables"
tables.mkdir(exist_ok=True)

results = pd.read_csv(
    tables / "portfolio_returns.csv",
    parse_dates=["Date"]
)

RISK_FREE = 0.02
RF_MONTHLY = (1 + RISK_FREE)**(1/12) - 1

# ----------------------------------------
# 2. ALTERNATIVE ESTIMATION WINDOWS
# ----------------------------------------

window_results = []

original_lookback = pa.LOOKBACK

# Common testing period for all windows
common_start = pa.returns.index[84]

try:

    for window in [36, 60, 84]:

        pa.LOOKBACK = window

        scenario_results, _ = pa.backtest(
            pa.BASE_COST
        )

        # Compare all portfolios over
        # the same testing period
        scenario_results = scenario_results[
            scenario_results["Date"] >= common_start
        ].copy()

        summary = pa.summarize(
            scenario_results
        ).reset_index()

        summary = summary.rename(
            columns={"index": "Portfolio"}
        )

        summary["Estimation Window (Months)"] = window

        summary["Testing Start"] = common_start

        window_results.append(summary)

finally:

    pa.LOOKBACK = original_lookback

window_table = pd.concat(
    window_results,
    ignore_index=True
)

window_table.to_csv(
    tables / "estimation_window_sensitivity.csv",
    index=False
)

print("\nEstimation Window Sensitivity:")
print(window_table.round(3).to_string())

# ----------------------------------------
# 3. PREPARE MATCHED PORTFOLIO RETURNS
# ----------------------------------------

monthly = results.pivot(
    index="Date",
    columns="Portfolio",
    values="Net Return"
).sort_index()

if monthly.isna().any().any():

    raise ValueError(
        "Missing portfolio return observations."
    )

# ----------------------------------------
# 4. PERFORMANCE FUNCTIONS
# ----------------------------------------

def annualized_volatility(r):

    return np.std(r, ddof=1) * np.sqrt(12)


def sharpe_ratio(r):

    volatility = np.std(r, ddof=1)

    if volatility == 0:
        return np.nan

    return (
        np.mean(r - RF_MONTHLY)
        / volatility
        * np.sqrt(12)
    )


def maximum_drawdown(r):

    wealth = np.concatenate(
        ([1.0], np.cumprod(1 + r))
    )

    peak = np.maximum.accumulate(wealth)

    drawdown = wealth / peak - 1

    return drawdown.min()

# ----------------------------------------
# 5. MOVING-BLOCK BOOTSTRAP
# ----------------------------------------

N_BOOTSTRAPS = 5000
BLOCK_LENGTH = 6

rng = np.random.default_rng(42)

n = len(monthly)

n_blocks = int(
    np.ceil(n / BLOCK_LENGTH)
)

# Generate identical sampling indices
# for all portfolio comparisons

bootstrap_indices = []

for _ in range(N_BOOTSTRAPS):

    starts = rng.integers(
        0,
        n - BLOCK_LENGTH + 1,
        size=n_blocks
    )

    indices = np.concatenate([
        np.arange(start, start + BLOCK_LENGTH)
        for start in starts
    ])[:n]

    bootstrap_indices.append(indices)

bootstrap_indices = np.array(
    bootstrap_indices
)

# ----------------------------------------
# 6. BOOTSTRAP RISK REDUCTION
# ----------------------------------------

bootstrap_results = []

spy = monthly["SPY Benchmark"].values

for portfolio in monthly.columns:

    if portfolio == "SPY Benchmark":
        continue

    portfolio_returns = monthly[
        portfolio
    ].values

    observed_difference = (
        annualized_volatility(spy)
        - annualized_volatility(portfolio_returns)
    )

    simulated_differences = []

    for indices in bootstrap_indices:

        sampled_spy = spy[indices]

        sampled_portfolio = (
            portfolio_returns[indices]
        )

        difference = (
            annualized_volatility(sampled_spy)
            - annualized_volatility(sampled_portfolio)
        )

        simulated_differences.append(
            difference
        )

    lower, upper = np.percentile(
        simulated_differences,
        [2.5, 97.5]
    )

    bootstrap_results.append({
        "Test": "Volatility Reduction",
        "Portfolio": portfolio,
        "Benchmark": "SPY Benchmark",
        "Observed Difference": observed_difference,
        "Lower 95% CI": lower,
        "Upper 95% CI": upper,
        "Units": "Decimal annualized volatility",
        "CI Excludes Zero": (
            lower > 0 or upper < 0
        )
    })

# ----------------------------------------
# 7. BOOTSTRAP SHARPE RATIO DIFFERENCES
# ----------------------------------------

optimized = [
    "Minimum Variance",
    "Maximum Sharpe"
]

benchmarks = [
    "Traditional 60-40",
    "Equal Weight"
]

for portfolio in optimized:

    for benchmark in benchmarks:

        p = monthly[portfolio].values

        b = monthly[benchmark].values

        observed_difference = (
            sharpe_ratio(p)
            - sharpe_ratio(b)
        )

        simulated_differences = []

        for indices in bootstrap_indices:

            difference = (
                sharpe_ratio(p[indices])
                - sharpe_ratio(b[indices])
            )

            simulated_differences.append(
                difference
            )

        lower, upper = np.nanpercentile(
            simulated_differences,
            [2.5, 97.5]
        )

        bootstrap_results.append({
            "Test": "Sharpe Ratio Improvement",
            "Portfolio": portfolio,
            "Benchmark": benchmark,
            "Observed Difference": observed_difference,
            "Lower 95% CI": lower,
            "Upper 95% CI": upper,
            "Units": "Sharpe ratio",
            "CI Excludes Zero": (
                lower > 0 or upper < 0
            )
        })

bootstrap_table = pd.DataFrame(
    bootstrap_results
)

bootstrap_table.to_csv(
    tables / "bootstrap_confidence_intervals.csv",
    index=False
)

print("\nBootstrap Confidence Intervals:")
print(bootstrap_table.round(4).to_string())

# ----------------------------------------
# 8. MARKET STRESS ANALYSIS
# ----------------------------------------

stress_periods = {

    "COVID-19 Market Decline": (
        "2020-02-01",
        "2020-03-31"
    ),

    "2022 Monetary Tightening": (
        "2022-01-01",
        "2022-12-31"
    )
}

stress_results = []

for period, dates in stress_periods.items():

    start, end = dates

    period_returns = monthly.loc[start:end]

    if period_returns.empty:
        continue

    for portfolio in period_returns.columns:

        r = period_returns[portfolio].values

        cumulative_return = (
            np.prod(1 + r) - 1
        )

        stress_results.append({
            "Stress Period": period,
            "Portfolio": portfolio,
            "Months": len(r),
            "Cumulative Return (%)":
                cumulative_return * 100,
            "Maximum Drawdown (%)":
                maximum_drawdown(r) * 100,
            "Ending Value of $10000":
                np.prod(1 + r) * 10000
        })

stress_table = pd.DataFrame(
    stress_results
)

stress_table.to_csv(
    tables / "market_stress_analysis.csv",
    index=False
)

print("\nMarket Stress Analysis:")
print(stress_table.round(3).to_string())

# ----------------------------------------
# 9. TRANSACTION COST IMPACT
# ----------------------------------------

costs = pd.read_csv(
    tables / "transaction_cost_sensitivity.csv"
)

cost_impact = []

for portfolio, group in costs.groupby(
    "Portfolio"
):

    baseline = group[
        group["Transaction Cost (bps)"] == 0
    ].iloc[0]

    for _, row in group.iterrows():

        cost_impact.append({
            "Portfolio": portfolio,

            "Transaction Cost (bps)":
                row["Transaction Cost (bps)"],

            "Net Annualized Return (%)":
                row["Net Annualized Return (%)"],

            "Annual Return Reduction (pp)":
                baseline["Net Annualized Return (%)"]
                - row["Net Annualized Return (%)"],

            "Sharpe Ratio":
                row["Sharpe Ratio"],

            "Sharpe Ratio Reduction":
                baseline["Sharpe Ratio"]
                - row["Sharpe Ratio"]
        })

cost_impact_table = pd.DataFrame(
    cost_impact
)

cost_impact_table.to_csv(
    tables / "transaction_cost_impact.csv",
    index=False
)

print("\nTransaction Cost Impact:")
print(cost_impact_table.round(3).to_string())

# ----------------------------------------
# 10. VALIDATION
# ----------------------------------------

assert len(bootstrap_table) == 8

assert set(
    window_table["Estimation Window (Months)"]
) == {36, 60, 84}

assert window_table["Months"].nunique() == 1

assert (
    bootstrap_table["Lower 95% CI"]
    <= bootstrap_table["Upper 95% CI"]
).all()

print("\nRobustness analysis completed.")
