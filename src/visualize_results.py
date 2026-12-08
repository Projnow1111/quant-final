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
