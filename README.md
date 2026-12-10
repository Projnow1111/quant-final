# BMGT347 Multi-Asset Allocation and Portfolio Construction

## Team Members

Karleigh Mullineaux, Katherine Dodge, Chubing Fang 

## Primary Research Question

Can multi-asset allocation reduce risk for a risk-averse investor concentrated in U.S. securities, and do optimized portfolios improve on simple diversification after costs?

## Research Objectives

1. Evaluate whether multi-asset diversification reduces portfolio volatility and downside risk relative to a concentrated U.S. equity portfolio.
2. Compare optimized portfolios against traditional and equally weighted diversification strategies.
3. Determine whether the benefits of portfolio optimization remain after transaction costs.
4. Evaluate portfolio preferences across different levels of investor risk aversion.
5. Assess the robustness and statistical uncertainty of the empirical findings.

## ETF data

We use Yahoo Finance adjusted closing prices for SPY, EFA, EEM, IEF, TLT,
LQD, HYG, GLD, and DBC. We take the last trading day's price each month and
calculate the return as the current month's price divided by the prior month's
price, minus one. December 2009 supplies the starting price for January 2010.

The sample contains 192 monthly returns per ETF from January 2010 through
December 2025. Returns in the data file are decimals, so 0.02 means 2%.

## Reproduce the Results

Run the following commands from the repository root:

```bash
python -m pip install -r requirements.txt
python src/summarize_etfs.py
python src/correlation_analysis.py
python src/portfolio_analysis.py
python src/robustness_analysis.py
python src/visualize_results.py
```

The repository contains the original raw and processed financial data used in the analysis.

To retrieve the historical source data again:

```bash
python src/build_data.py
```

### Output Locations

- `data/raw/`: Original financial price data
- `data/processed/`: Monthly ETF returns
- `tables/`: Statistical results and portfolio performance
- `figures/`: Financial and statistical visualizations

All reported portfolio results are based on historical data and do not represent guaranteed future investment performance.



## Outputs

- `data/raw/daily_adjusted_prices.csv` contains daily adjusted closing prices.
- `data/processed/monthly_returns.csv` is the input for the portfolio backtests.
- `tables/etf_summary.csv` reports each ETF's observation count, compound annual growth rate, and annualized volatility. Both statistics are percentages.

## Validation

We recalculated SPY's January 2010 return using the adjusted closing pricesfor December 31, 2009 and January 29, 2010. The result was −3.6343%,matching the first SPY return in the processed file.

## Data Selection and Justification

Historical adjusted closing prices were obtained from Yahoo Finance using the `yfinance` Python library. The sample covers January 2010 through December 2025, providing 192 monthly return observations for each of the nine selected exchange-traded funds (ETFs), totaling 1,728 individual ETF return observations.

### ETF Selection

The ETFs were selected to represent distinct asset classes and sources of financial risk:

| ETF | Asset Class | Reason for Inclusion |
| --- | --- | --- |
| SPY | U.S. equities | Domestic equity benchmark |
| EFA | Developed international equities | Geographic diversification |
| EEM | Emerging market equities | Exposure to emerging economies |
| IEF | Intermediate-term Treasury bonds | Interest rate exposure and portfolio stability |
| TLT | Long-term Treasury bonds | Long-duration interest rate exposure |
| LQD | Investment-grade corporate bonds | Corporate credit exposure |
| HYG | High-yield corporate bonds | Higher-risk credit exposure |
| GLD | Gold | Alternative asset diversification |
| DBC | Commodities | Commodity and inflation-sensitive exposure |

### Data Processing

Adjusted closing prices are used to account for applicable distributions and corporate actions. Monthly returns are calculated using the last available trading price of each month.

Monthly returns are calculated as:

$$
R_{i,t} = \frac{P_{i,t}}{P_{i,t-1}} - 1
$$

Where:

- $R_{i,t}$ = Monthly return of ETF i in month t
- $P_{i,t}$ = Adjusted closing price at the end of month t
- $P_{i,t-1}$ = Adjusted closing price at the end of the previous month

December 2009 price data is included to calculate the first monthly return in January 2010.

### Sample Period Justification

The selected sample includes periods of economic expansion, market downturns, the COVID-19 pandemic, inflationary pressures, and changing monetary policy. These different market environments provide a useful setting for evaluating portfolio diversification and risk-adjusted performance.

The 16-year sample also provides sufficient historical observations to estimate asset correlations, expected returns, and covariance matrices while allowing for out-of-sample portfolio testing.

### Relevance to the Research Question

The selected ETFs allow the project to evaluate whether allocating investments beyond U.S. equities can reduce portfolio risk for a risk-averse investor.

SPY serves as the concentrated U.S. equity benchmark, while the remaining ETFs provide exposure to international equities, government bonds, corporate bonds, gold, and commodities.

These asset classes may respond differently to economic conditions, interest rate changes, inflation, and market uncertainty. Combining them allows the project to investigate whether diversification reduces 
portfolio volatility and whether optimized allocations improve risk-adjusted performance after transaction costs.

### Data Sources

- **Primary data source:** [Yahoo Finance](https://finance.yahoo.com/)
- **Data collection method:** [yfinance Python Library](https://pypi.org/project/yfinance/)
- **Return frequency:** Monthly
- **Sample period:** January 2010 - December 2025
- **Number of ETFs:** 9
- **Observations per ETF:** 192
- **Total return observations:** 1,728

## Data Selection and Justification

Historical adjusted closing prices were obtained from Yahoo Finance using the `yfinance` Python library. The sample covers January 2010 through December 2025, providing 192 monthly return observations for each of the nine selected exchange-traded funds (ETFs), totaling 1,728 individual ETF return observations.

### ETF Selection

The ETFs were selected to represent distinct asset classes and sources of financial risk:

| ETF | Asset Class | Reason for Inclusion |
| --- | --- | --- |
| SPY | U.S. equities | Domestic equity benchmark |
| EFA | Developed international equities | Geographic diversification |
| EEM | Emerging market equities | Exposure to emerging economies |
| IEF | Intermediate-term Treasury bonds | Interest rate exposure and portfolio stability |
| TLT | Long-term Treasury bonds | Long-duration interest rate exposure |
| LQD | Investment-grade corporate bonds | Corporate credit exposure |
| HYG | High-yield corporate bonds | Higher-risk credit exposure |
| GLD | Gold | Alternative asset diversification |
| DBC | Commodities | Commodity and inflation-sensitive exposure |

### Data Processing

Adjusted closing prices are used to account for applicable distributions and corporate actions. 
Monthly returns are calculated using the last available trading price of each month.

Monthly returns are calculated as:

$$
R_{i,t} = \frac{P_{i,t}}{P_{i,t-1}} - 1
$$

Where:

- $R_{i,t}$ = Monthly return of ETF i in month t
- $P_{i,t}$ = Adjusted closing price at the end of month t
- $P_{i,t-1}$ = Adjusted closing price at the end of the previous month

December 2009 price data is included to calculate the first monthly return in January 2010.

### Relevance to the Research Question

The selected ETFs allow the project to evaluate whether allocating investments beyond U.S. equities can reduce portfolio risk for a risk-averse investor.

SPY serves as the concentrated U.S. equity benchmark, while the remaining ETFs provide exposure to international equities, government bonds, corporate bonds, gold, and commodities.

These asset classes may respond differently to economic conditions, interest rate changes, inflation, and market uncertainty. Combining them allows the project to investigate whether diversification reduces portfolio volatility and whether optimized allocations improve risk-adjusted performance after transaction costs.

### Data Sources

- **Primary data source:** [Yahoo Finance](https://finance.yahoo.com/)
- **Data collection method:** [yfinance Python Library](https://pypi.org/project/yfinance/)
- **Return frequency:** Monthly
- **Sample period:** January 2010 - December 2025
- **Number of ETFs:** 9
- **Observations per ETF:** 192
- **Total return observations:** 1,728

## Quantitative Methodology

### Descriptive Statistics

Individual ETF performance is evaluated using compound annual growth rates and annualized volatility.

Annualized compound return is calculated as:

$$
CAGR=\left(\prod_{t=1}^{T}(1+R_t)\right)^{12/T}-1
$$

Annualized volatility is calculated as:

$$
\sigma_{annual}=\sigma_{monthly}\sqrt{12}
$$

These measures allow for consistent comparisons of historical investment returns and risk across asset classes.

### Correlation and Covariance Analysis

Pearson correlation coefficients are calculated using monthly ETF returns.

$$
\rho_{ij}=\frac{Cov(R_i,R_j)}{\sigma_i\sigma_j}
$$

The monthly covariance matrix is annualized by multiplying it by 12.

Correlation and covariance analysis are used to identify diversification opportunities and estimate portfolio risk.

Assets with lower correlations may reduce aggregate portfolio volatility because their returns do not necessarily move together.

### Portfolio Construction

Five portfolio strategies are evaluated:

| Portfolio | Allocation | Purpose |
| --- | --- | --- |
| SPY Benchmark | 100% SPY | Concentrated U.S. equity benchmark |
| Traditional 60/40 | 60% SPY and 40% IEF | Traditional stock-bond diversification |
| Equal Weight | 1/9 allocated to each ETF | Simple multi-asset diversification |
| Minimum Variance | Optimized allocation | Minimize estimated portfolio risk |
| Maximum Sharpe | Optimized allocation | Maximize estimated excess return per unit of risk |

The traditional and equally weighted portfolios provide transparent benchmarks for determining whether optimization creates additional value.

### Mean-Variance Optimization

Portfolio optimization is based on Modern Portfolio Theory developed by Markowitz (1952).

Expected portfolio return is calculated as:

$$
E(R_p)=w^\top\mu
$$

Portfolio variance is calculated as:

$$
\sigma_p^2=w^\top\Sigma w
$$

Where:

- $w$ represents the vector of portfolio weights.
- $\mu$ represents the vector of annualized arithmetic mean asset returns.
- $\Sigma$ represents the annualized covariance matrix.
- $\sigma_p^2$ represents portfolio variance.

### Minimum Variance Portfolio

The minimum variance portfolio minimizes estimated portfolio variance:

$$
\min_w w^\top\Sigma w
$$

This strategy is relevant to risk-averse investors because its primary objective is reducing portfolio volatility.

### Maximum Sharpe Portfolio

The maximum Sharpe portfolio maximizes estimated excess return per unit of risk:

$$
\max_w\frac{w^\top\mu-R_f}{\sqrt{w^\top\Sigma w}}
$$

A constant effective annual risk-free rate of 2% is assumed.

The equivalent monthly risk-free rate is calculated as:

$$
R_{f,m}=(1.02)^{1/12}-1
$$

The optimization uses 12 times the monthly risk-free rate to maintain consistency with annualized arithmetic expected returns.

The constant risk-free rate is a simplifying modeling assumption rather than an estimate of historical monthly Treasury yields.

### Optimization Constraints

The optimized portfolios are subject to the following constraints:

$$
\sum_{i=1}^{N}w_i=1
$$

$$
0\leq w_i\leq0.40
$$

- Portfolios must be fully invested.
- Short selling is prohibited.
- Leverage is prohibited.
- Individual ETF allocations cannot exceed 40%.
- The 40% maximum allocation applies only to optimized portfolios.

The allocation limit is an illustrative diversification constraint intended to reduce excessive concentration.

Optimization is implemented using the Sequential Least Squares Programming (SLSQP) algorithm in the SciPy Python library.

### Out-of-Sample Backtesting

A rolling 60-month estimation window is used to estimate expected asset returns and covariance matrices.

| Period | Purpose |
| --- | --- |
| January 2010 - December 2014 | Initial estimation period |
| January 2015 - December 2025 | Out-of-sample testing period |

Portfolio weights are recalculated monthly using only information available before the subsequent monthly return is realized.

All five strategies are evaluated over the same 132-month out-of-sample testing period.

This approach reduces look-ahead bias and provides a more realistic evaluation of historical portfolio performance.

### Transaction Costs and Portfolio Turnover

The base-case transaction cost assumption is 10 basis points, or 0.10%, per dollar traded.

Portfolio turnover is calculated as:

$$
Turnover_t=\sum_{i=1}^{N}|w_{i,t}^{target}-w_{i,t}^{pretrade}|
$$

Pre-trade weights reflect portfolio weight changes caused by market movements during the preceding month.

Transaction costs are calculated as:

$$
TC_t=c\times Turnover_t
$$

Net portfolio returns are calculated as:

$$
R_{net,t}=(1-TC_t)(1+R_{gross,t})-1
$$

Transaction cost sensitivity is evaluated at 0, 5, 10, and 25 basis points per dollar traded.

Initial portfolio establishment and final liquidation costs are excluded. Investor-specific taxes are also excluded.

These assumptions allow the project to evaluate whether portfolio optimization provides economically meaningful benefits after modeled implementation costs.

### Portfolio Performance Evaluation

Portfolio performance is evaluated using the following metrics:

| Metric | Purpose |
| --- | --- |
| Gross annualized return | Performance before transaction costs |
| Net annualized return | Performance after transaction costs |
| Annualized volatility | Total portfolio risk |
| Sharpe ratio | Excess return per unit of risk |
| Maximum drawdown | Largest observed peak-to-trough loss |
| Annualized turnover | Estimated trading activity |
| Annualized trading cost | Estimated implementation cost |
| Ending portfolio value | Growth of an initial $10,000 investment |

The annualized Sharpe ratio is calculated using monthly net excess returns:

$$
S_p=\sqrt{12}\frac{\overline{R_{p,m}-R_{f,m}}}{\sigma_{p,m}}
$$

### Risk Reduction Relative to SPY

Diversification benefits are measured by calculating the percentage reduction in annualized portfolio volatility relative to the SPY benchmark.

$$
RiskReduction_p=\frac{\sigma_{SPY}-\sigma_p}{\sigma_{SPY}}\times100
$$

Positive values indicate lower historical volatility relative to the concentrated U.S. equity benchmark.

### Investor Utility and Risk Aversion

Mean-variance certainty-equivalent returns are calculated as:

$$
CE_p=E(R_{net,p})-\frac{1}{2}A\sigma_p^2
$$

Where:

- $CE_p$ represents the certainty-equivalent return.
- $E(R_{net,p})$ represents annualized arithmetic mean net return.
- $A$ represents the investor's risk-aversion coefficient.
- $\sigma_p^2$ represents annualized portfolio variance.

Risk-aversion coefficients of 1, 3, 5, and 10 are examined.

These coefficients are illustrative modeling assumptions rather than empirically estimated investor preferences.

Higher risk-aversion coefficients impose a larger penalty on portfolio variance.

This analysis directly addresses the research question by evaluating whether investors with different risk preferences favor different portfolio strategies.

### Methodological Limitations

- Historical returns may not predict future investment performance.
- Expected returns and covariance matrices are subject to estimation error.
- Correlations may change across economic environments.
- A constant risk-free rate is assumed.
- Transaction costs are simplified estimates.
- Taxes and initial portfolio establishment costs are excluded.
- Monthly observations do not capture intramonth drawdowns.
- The selected ETFs may introduce retrospective asset-selection bias.
- Risk-aversion coefficients and allocation limits are illustrative assumptions.

The findings should therefore be interpreted as historical evidence rather than guaranteed future investment outcomes.

### Academic References

- DeMiguel, V., Garlappi, L., & Uppal, R. (2009). Optimal Versus Naive Diversification: How Inefficient Is the 1/N Portfolio Strategy? *The Review of Financial Studies, 22*(5), 1915-1953. https://doi.org/10.1093/rfs/hhm075

## Financial Visualizations

### ETF Correlation Heatmap

![Correlation Heatmap](figures/correlation_heatmap.png)

Illustrates historical relationships between ETF returns and potential sources of diversification.

### Cumulative Portfolio Performance

![Cumulative Returns](figures/cumulative_returns.png)

Compares the growth of an initial $10,000 investment across all five portfolio strategies after transaction costs.

### Portfolio Drawdowns

![Portfolio Drawdowns](figures/portfolio_drawdowns.png)

Compares historical peak-to-trough portfolio losses.

### Risk-Return Comparison

![Risk Return](figures/risk_return.png)

Illustrates the relationship between annualized portfolio returns and annualized volatility.

### Transaction Cost Sensitivity

![Transaction Cost Sensitivity](figures/transaction_cost_sensitivity.png)

Evaluates the impact of increasing transaction costs on realized net Sharpe ratios.

### Estimation Window Sensitivity

![Estimation Window Sensitivity](figures/estimation_window_sensitivity.png)

Compares portfolio performance using 36-, 60-, and 84-month estimation windows over a common testing period.

### Market Stress Analysis

![Market Stress Analysis](figures/market_stress_analysis.png)

Compares portfolio performance during the COVID-19 market decline and the 2022 monetary tightening environment.

### Bootstrap Confidence Intervals

![Bootstrap Confidence Intervals](figures/bootstrap_confidence_intervals.png)

Displays individual 95% bootstrap confidence intervals for differences in realized net Sharpe ratios.

### Investor Utility and Risk Aversion

![Investor Utility](figures/investor_utility.png)

Compares mean-variance certainty-equivalent returns across different illustrative levels of investor risk aversion.

## Statistical Outputs

All statistical results are stored as CSV files to support transparency, reproducibility, and independent verification.

| Output | Description |
| --- | --- |
| [ETF Summary](tables/etf_summary.csv) | Individual ETF returns and volatility |
| [Correlation Matrix](tables/correlation_matrix.csv) | Pairwise ETF correlations |
| [Covariance Matrix](tables/covariance_matrix.csv) | Annualized ETF covariance matrix |
| [Portfolio Performance](tables/portfolio_performance.csv) | Portfolio performance and risk metrics |
| [Portfolio Returns](tables/portfolio_returns.csv) | Monthly gross and net portfolio returns |
| [Portfolio Weights](tables/portfolio_weights.csv) | Monthly portfolio allocations |
| [Risk Reduction Comparison](tables/risk_reduction_comparison.csv) | Risk reduction relative to SPY |
| [Investor Utility](tables/investor_utility.csv) | Certainty-equivalent returns and portfolio rankings |
| [Transaction Cost Sensitivity](tables/transaction_cost_sensitivity.csv) | Performance under alternative trading costs |
| [Transaction Cost Impact](tables/transaction_cost_impact.csv) | Changes in returns and Sharpe ratios due to costs |
| [Estimation Window Sensitivity](tables/estimation_window_sensitivity.csv) | Performance under alternative estimation windows |
| [Bootstrap Confidence Intervals](tables/bootstrap_confidence_intervals.csv) | Statistical uncertainty surrounding performance differences |
| [Market Stress Analysis](tables/market_stress_analysis.csv) | Portfolio performance during selected stress periods |

## Repository Organization

| Directory | Purpose |
| --- | --- |
| `src/` | Python data collection and quantitative analysis scripts |
| `data/raw/` | Original historical adjusted closing prices |
| `data/processed/` | Processed monthly ETF returns |
| `tables/` | Statistical results and portfolio performance outputs |
| `figures/` | Financial and statistical visualizations |

## Version Control and Reproducibility

GitHub is used to maintain version control and store all project scripts, documentation, financial data, statistical outputs, tables, and figures.

Python dependencies are documented in `requirements.txt`.

The repository includes the original input data used in the analysis, allowing the statistical results and visualizations to be reproduced without retrieving the historical financial data again.

The economic and financial interpretation of the empirical findings is provided in the separately submitted written research report.
