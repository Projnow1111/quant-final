from pathlib import Path
import pandas as pd
import numpy as np
from scipy.optimize import minimize

# ----------------------------------------
# 1. LOAD DATA AND DEFINE ASSUMPTIONS
# ----------------------------------------

project = Path(__file__).resolve().parents[1]

returns = pd.read_csv(
    project / "data/processed/monthly_returns.csv",
    index_col="Date",
    parse_dates=True
).sort_index()

if returns.shape != (192, 9):
    raise ValueError("Unexpected data dimensions.")

if returns.isna().any().any():
    raise ValueError("Missing return observations.")

assets = returns.columns.tolist()
n = len(assets)

LOOKBACK = 60
RISK_FREE = 0.02
RF_MONTHLY = (1 + RISK_FREE)**(1/12) - 1
BASE_COST = 0.001
MAX_WEIGHT = 0.40

tables = project / "tables"
tables.mkdir(exist_ok=True)

# ----------------------------------------
# 2. DEFINE BENCHMARK PORTFOLIOS
# ----------------------------------------

spy_weights = np.zeros(n)
spy_weights[assets.index("SPY")] = 1.0

traditional_weights = np.zeros(n)
traditional_weights[assets.index("SPY")] = 0.60
traditional_weights[assets.index("IEF")] = 0.40

equal_weights = np.ones(n) / n

strategies = [
    "SPY Benchmark",
    "Traditional 60-40",
    "Equal Weight",
    "Minimum Variance",
    "Maximum Sharpe"
]

# ----------------------------------------
# 3. PORTFOLIO OPTIMIZATION
# ----------------------------------------

def optimize_portfolio(history, strategy):

    expected_returns = history.mean().values * 12
    covariance = history.cov().values * 12

    def portfolio_variance(weights):
        return weights @ covariance @ weights

    def negative_sharpe(weights):

        expected_return = weights @ expected_returns

        volatility = np.sqrt(
            portfolio_variance(weights)
        )

        if volatility <= 0:
            return 1e10

        return -(
            expected_return - RF_MONTHLY * 12
        ) / volatility

    constraints = [{
        "type": "eq",
        "fun": lambda w: np.sum(w) - 1
    }]

    bounds = [(0, MAX_WEIGHT)] * n

    if strategy == "Minimum Variance":
        objective = portfolio_variance
    else:
        objective = negative_sharpe

    result = minimize(
        objective,
        equal_weights,
        method="SLSQP",
        bounds=bounds,
        constraints=constraints,
        options={
            "maxiter": 1000,
            "ftol": 1e-10
        }
    )

    if not result.success:
        raise RuntimeError(result.message)

    if not np.isclose(result.x.sum(), 1):
        raise ValueError("Weights do not sum to 1.")

    return result.x

# ----------------------------------------
# 4. OUT-OF-SAMPLE BACKTEST
# ----------------------------------------

def backtest(transaction_cost, start_index=None):

    if start_index is None:
        start_index = LOOKBACK

    if start_index < LOOKBACK or start_index >= len(returns):
        raise ValueError("Invalid backtest starting index.")):

    results = []
    weights_history = []

    previous_weights = {
        strategy: None for strategy in strategies
    }

   for t in range(start_index, len(returns)):

        # Only use returns known before period t
        history = returns.iloc[t-LOOKBACK:t]

        current_returns = returns.iloc[t].values
        date = returns.index[t]

        target_weights = {
            "SPY Benchmark": spy_weights,
            "Traditional 60-40": traditional_weights,
            "Equal Weight": equal_weights,
            "Minimum Variance": optimize_portfolio(
                history, "Minimum Variance"
            ),
            "Maximum Sharpe": optimize_portfolio(
                history, "Maximum Sharpe"
            )
        }

        for strategy, weights in target_weights.items():

            # Initial allocations assumed already held
            if previous_weights[strategy] is None:
                turnover = 0.0
            else:
                turnover = np.abs(
                    weights -
                    previous_weights[strategy]
                ).sum()

            cost = transaction_cost * turnover

            gross_return = weights @ current_returns

            net_return = (
                (1 - cost) * (1 + gross_return) - 1
            )

            results.append({
                "Date": date,
                "Portfolio": strategy,
                "Gross Return": gross_return,
                "Net Return": net_return,
                "Turnover": turnover,
                "Trading Cost": cost
            })

            weight_record = {
                "Date": date,
                "Portfolio": strategy
            }

            weight_record.update(
                dict(zip(assets, weights))
            )

            weights_history.append(weight_record)

            # Calculate drifted weights after market
            # movements for next month's turnover
            previous_weights[strategy] = (
                weights * (1 + current_returns)
            ) / (1 + gross_return)

    return (
        pd.DataFrame(results),
        pd.DataFrame(weights_history)
    )

# ----------------------------------------
# 5. PERFORMANCE METRICS
# ----------------------------------------

def calculate_metrics(group):

    r = group["Net Return"]

    wealth = (1 + r).cumprod()

    annual_return = (
        wealth.iloc[-1]**(12 / len(r)) - 1
    )

    annual_volatility = r.std() * np.sqrt(12)

    excess_returns = r - RF_MONTHLY

    sharpe = (
        excess_returns.mean() /
        r.std() * np.sqrt(12)
    )

    # Include initial wealth of $1
    wealth_with_start = np.concatenate(
        ([1.0], wealth.values)
    )

    running_peak = np.maximum.accumulate(
        wealth_with_start
    )

    drawdown = (
        wealth_with_start / running_peak - 1
    )

    gross_annual_return = (
        (1 + group["Gross Return"]).prod()
        **(12 / len(r)) - 1
    )

    return pd.Series({
        "Months": len(r),
        "Gross Annualized Return (%)":
            gross_annual_return * 100,
        "Net Annualized Return (%)":
            annual_return * 100,
        "Annualized Volatility (%)":
            annual_volatility * 100,
        "Sharpe Ratio": sharpe,
        "Maximum Drawdown (%)":
            drawdown.min() * 100,
        "Annualized Turnover (%)":
            group["Turnover"].mean() * 12 * 100,
        "Annualized Trading Cost (%)":
            group["Trading Cost"].mean() * 12 * 100,
        "Ending Value of $10000":
            wealth.iloc[-1] * 10000
    })

def summarize(results):

    records = {}

    for strategy, group in results.groupby("Portfolio"):
        records[strategy] = calculate_metrics(group)

    return pd.DataFrame(records).T

# ----------------------------------------
# 6. RUN BASE-CASE BACKTEST
# ----------------------------------------

results, weights = backtest(BASE_COST)

performance = summarize(results)

results.to_csv(
    tables / "portfolio_returns.csv",
    index=False
)

weights.to_csv(
    tables / "portfolio_weights.csv",
    index=False
)

performance.to_csv(
    tables / "portfolio_performance.csv"
)

print("\nPortfolio Performance:")
print(performance.round(3).to_string())

# ----------------------------------------
# 7. TRANSACTION COST SENSITIVITY
# ----------------------------------------

sensitivity = []

for cost_bps in [0, 5, 10, 25]:

    cost = cost_bps / 10000

    scenario_results, _ = backtest(cost)

    scenario_summary = summarize(
        scenario_results
    ).reset_index()

    scenario_summary = scenario_summary.rename(
        columns={"index": "Portfolio"}
    )

    scenario_summary["Transaction Cost (bps)"] = (
        cost_bps
    )

    sensitivity.append(scenario_summary)

sensitivity_table = pd.concat(
    sensitivity,
    ignore_index=True
)

sensitivity_table.to_csv(
    tables / "transaction_cost_sensitivity.csv",
    index=False
)

print("\nTransaction Cost Sensitivity:")
print(sensitivity_table.round(3).to_string())

# ----------------------------------------
# 8. VALIDATION
# ----------------------------------------

assert np.allclose(
    weights[assets].sum(axis=1), 1
)

assert (weights[assets] >= -1e-8).all().all()

assert results["Date"].nunique() == 132

assert (results["Trading Cost"] >= 0).all()

print("\nAll portfolio validation checks passed.")
# ----------------------------------------
# 9. INVESTOR UTILITY AND RISK AVERSION
# ----------------------------------------

risk_aversion_levels = [1, 3, 5, 10]

utility_results = []

for strategy, group in results.groupby("Portfolio"):

    annual_mean = group["Net Return"].mean() * 12

    annual_variance = group["Net Return"].var() * 12

    annual_volatility = np.sqrt(annual_variance)

    for A in risk_aversion_levels:

        certainty_equivalent = (
            annual_mean
            - 0.5 * A * annual_variance
        )

        utility_results.append({

            "Portfolio": strategy,

            "Risk Aversion": A,

            "Annualized Mean Return (%)":
                annual_mean * 100,

            "Annualized Volatility (%)":
                annual_volatility * 100,

            "Certainty Equivalent Return (%)":
                certainty_equivalent * 100

        })

utility_table = pd.DataFrame(utility_results)

utility_table["Rank"] = utility_table.groupby(
    "Risk Aversion"
)["Certainty Equivalent Return (%)"].rank(
    ascending=False,
    method="min"
).astype(int)

utility_table = utility_table.sort_values(
    ["Risk Aversion", "Rank"]
)

utility_table.to_csv(
    tables / "investor_utility.csv",
    index=False
)

print("\nInvestor Utility Analysis:")
print(utility_table.round(3).to_string(index=False))

# ----------------------------------------
# 10. RISK REDUCTION RELATIVE TO SPY
# ----------------------------------------

risk_comparison = performance.copy()

spy_volatility = performance.loc[
    "SPY Benchmark",
    "Annualized Volatility (%)"
]

spy_return = performance.loc[
    "SPY Benchmark",
    "Net Annualized Return (%)"
]

spy_drawdown = performance.loc[
    "SPY Benchmark",
    "Maximum Drawdown (%)"
]

risk_comparison["Risk Reduction vs SPY (%)"] = (

    (spy_volatility -
     risk_comparison["Annualized Volatility (%)"])

    / spy_volatility * 100
)

risk_comparison["Return Difference vs SPY (pp)"] = (

    risk_comparison["Net Annualized Return (%)"]

    - spy_return
)

risk_comparison["Drawdown Improvement vs SPY (pp)"] = (

    risk_comparison["Maximum Drawdown (%)"]

    - spy_drawdown
)

risk_comparison.index.name = "Portfolio"

risk_comparison.to_csv(
    tables / "risk_reduction_comparison.csv"
)

print("\nRisk Reduction Relative to SPY:")
print(risk_comparison.round(3).to_string())

# ----------------------------------------
# 11. ADDITIONAL VALIDATION
# ----------------------------------------

assert len(utility_table) == 20

assert utility_table[
    "Certainty Equivalent Return (%)"
].notna().all()

assert np.isclose(
    risk_comparison.loc[
        "SPY Benchmark",
        "Risk Reduction vs SPY (%)"
    ],
    0
)

optimized_weights = weights[
    weights["Portfolio"].isin([
        "Minimum Variance",
        "Maximum Sharpe"
    ])
]

assert (
    optimized_weights[assets] <= MAX_WEIGHT + 1e-8
).all().all()

assert results.groupby("Portfolio").size().eq(132).all()

assert np.isfinite(
    results[["Gross Return", "Net Return"]]
).all().all()

assert not results.duplicated(
    subset=["Date", "Portfolio"]
).any()

print("\nAdditional validation checks passed.")

