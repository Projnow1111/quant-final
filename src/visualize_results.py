from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

project = Path(__file__).resolve().parents[1]

tables = project / "tables"
figures = project / "figures"

figures.mkdir(exist_ok=True)

# ----------------------------------------
# 1. CORRELATION HEATMAP
# ----------------------------------------

correlation = pd.read_csv(
    tables / "correlation_matrix.csv",
    index_col=0
)

fig, ax = plt.subplots(figsize=(10, 8))

image = ax.imshow(
    correlation,
    cmap="RdBu_r",
    vmin=-1,
    vmax=1
)

ax.set_xticks(range(len(correlation.columns)))
ax.set_yticks(range(len(correlation.index)))

ax.set_xticklabels(correlation.columns)
ax.set_yticklabels(correlation.index)

for i in range(len(correlation.index)):
    for j in range(len(correlation.columns)):

        value = correlation.iloc[i, j]

        ax.text(
            j, i,
            f"{value:.2f}",
            ha="center",
            va="center",
            color="white" if abs(value) > 0.6
            else "black"
        )

fig.colorbar(image, ax=ax)

ax.set_title("ETF Return Correlation: 2010-2025")

plt.tight_layout()
plt.savefig(
    figures / "correlation_heatmap.png",
    dpi=300
)
plt.close()

# ----------------------------------------
# 2. CUMULATIVE PORTFOLIO RETURNS
# ----------------------------------------

results = pd.read_csv(
    tables / "portfolio_returns.csv",
    parse_dates=["Date"]
)

monthly = results.pivot(
    index="Date",
    columns="Portfolio",
    values="Net Return"
).sort_index()

wealth = (1 + monthly).cumprod() * 10000

ax = wealth.plot(figsize=(12, 7))

ax.set_title("Growth of $10,000: 2015-2025")
ax.set_ylabel("Portfolio Value ($)")
ax.set_xlabel("Year")
ax.grid(alpha=0.3)

plt.tight_layout()
plt.savefig(
    figures / "cumulative_returns.png",
    dpi=300
)
plt.close()

# ----------------------------------------
# 3. PORTFOLIO DRAWDOWNS
# ----------------------------------------

running_max = wealth.cummax().clip(lower=10000)

drawdown = (wealth / running_max - 1) * 100

ax = drawdown.plot(figsize=(12, 7))

ax.set_title("Portfolio Drawdowns: 2015-2025")
ax.set_ylabel("Drawdown (%)")
ax.set_xlabel("Year")
ax.grid(alpha=0.3)

plt.tight_layout()
plt.savefig(
    figures / "portfolio_drawdowns.png",
    dpi=300
)
plt.close()

# ----------------------------------------
# 4. RISK-RETURN COMPARISON
# ----------------------------------------

performance = pd.read_csv(
    tables / "portfolio_performance.csv",
    index_col=0
)

fig, ax = plt.subplots(figsize=(11, 7))

for name, row in performance.iterrows():

    risk = row["Annualized Volatility (%)"]
    annual_return = row["Net Annualized Return (%)"]

    ax.scatter(
        risk,
        annual_return,
        s=100,
        label=name
    )

    ax.annotate(
        name,
        (risk, annual_return),
        xytext=(6, 6),
        textcoords="offset points"
    )

ax.set_xlabel("Annualized Volatility (%)")
ax.set_ylabel("Net Annualized Return (%)")
ax.set_title("Portfolio Risk-Return Comparison")
ax.grid(alpha=0.3)

plt.tight_layout()
plt.savefig(
    figures / "risk_return.png",
    dpi=300
)
plt.close()

print("All four figures generated successfully.")

# ----------------------------------------
# 6. TRANSACTION COST SENSITIVITY
# ----------------------------------------

costs = pd.read_csv(
    tables / "transaction_cost_sensitivity.csv"
)

cost_pivot = costs.pivot(
    index="Transaction Cost (bps)",
    columns="Portfolio",
    values="Sharpe Ratio"
)

ax = cost_pivot.plot(
    figsize=(11, 7),
    marker="o"
)

ax.set_title(
    "Sharpe Ratio Sensitivity to Trading Costs"
)

ax.set_xlabel("Transaction Cost (Basis Points)")
ax.set_ylabel("Net Sharpe Ratio")
ax.grid(alpha=0.3)

plt.tight_layout()

plt.savefig(
    figures / "transaction_cost_sensitivity.png",
    dpi=300
)

plt.close()

# ----------------------------------------
# 7. ESTIMATION WINDOW SENSITIVITY
# ----------------------------------------

windows = pd.read_csv(
    tables / "estimation_window_sensitivity.csv"
)

window_pivot = windows.pivot(
    index="Estimation Window (Months)",
    columns="Portfolio",
    values="Sharpe Ratio"
)

ax = window_pivot.plot(
    figsize=(11, 7),
    marker="o"
)

ax.set_title(
    "Portfolio Sensitivity to Estimation Window"
)

ax.set_xlabel("Estimation Window (Months)")
ax.set_ylabel("Net Sharpe Ratio")

ax.set_xticks([36, 60, 84])

ax.grid(alpha=0.3)

plt.tight_layout()

plt.savefig(
    figures / "estimation_window_sensitivity.png",
    dpi=300
)

plt.close()

# ----------------------------------------
# 8. MARKET STRESS PERFORMANCE
# ----------------------------------------

stress = pd.read_csv(
    tables / "market_stress_analysis.csv"
)

stress_pivot = stress.pivot(
    index="Stress Period",
    columns="Portfolio",
    values="Cumulative Return (%)"
)

ax = stress_pivot.plot(
    kind="bar",
    figsize=(12, 7)
)

ax.set_title(
    "Portfolio Performance During Market Stress"
)

ax.set_ylabel("Cumulative Return (%)")
ax.set_xlabel("Market Stress Period")

ax.axhline(
    0,
    color="black",
    linewidth=0.8
)

plt.xticks(rotation=0)

ax.grid(
    axis="y",
    alpha=0.3
)

plt.tight_layout()

plt.savefig(
    figures / "market_stress_analysis.png",
    dpi=300
)

plt.close()

# ----------------------------------------
# 9. BOOTSTRAP CONFIDENCE INTERVALS
# ----------------------------------------

bootstrap = pd.read_csv(
    tables / "bootstrap_confidence_intervals.csv"
)

sharpe_tests = bootstrap[
    bootstrap["Test"] ==
    "Sharpe Ratio Improvement"
].copy()

labels = (
    sharpe_tests["Portfolio"]
    + " vs. "
    + sharpe_tests["Benchmark"]
)

positions = np.arange(len(sharpe_tests))

fig, ax = plt.subplots(figsize=(12, 6))

for i, (_, row) in enumerate(
    sharpe_tests.iterrows()
):

    ax.hlines(
        i,
        row["Lower 95% CI"],
        row["Upper 95% CI"],
        linewidth=2
    )

    ax.scatter(
        row["Observed Difference"],
        i,
        s=50
    )

ax.axvline(
    0,
    color="black",
    linestyle="--"
)

ax.set_yticks(positions)
ax.set_yticklabels(labels)

ax.set_xlabel(
    "Difference in Net Sharpe Ratio"
)

ax.set_title(
    "Bootstrap 95% Confidence Intervals"
)

ax.grid(
    axis="x",
    alpha=0.3
)

plt.tight_layout()

plt.savefig(
    figures / "bootstrap_confidence_intervals.png",
    dpi=300
)

plt.close()
# ----------------------------------------
# 10. INVESTOR UTILITY VISUALIZATION
# ----------------------------------------

utility = pd.read_csv(
    tables / "investor_utility.csv"
)

utility_pivot = utility.pivot(
    index="Risk Aversion",
    columns="Portfolio",
    values="Certainty Equivalent Return (%)"
)

ax = utility_pivot.plot(
    figsize=(11, 7),
    marker="o",
    linewidth=2
)

ax.set_title(
    "Portfolio Utility Across Risk-Aversion Levels"
)

ax.set_xlabel(
    "Risk-Aversion Coefficient"
)

ax.set_ylabel(
    "Annualized Certainty Equivalent Return (%)"
)

ax.set_xticks([1, 3, 5, 10])

ax.axhline(
    0,
    color="black",
    linewidth=0.8
)

ax.grid(alpha=0.3)

ax.legend(title="Portfolio")

plt.tight_layout()

plt.savefig(
    figures / "investor_utility.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("Investor utility visualization completed.")


print("Robustness visualizations completed.")
