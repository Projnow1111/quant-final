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
- `report.md`: Complete research report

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

### Sample Period Justification

The selected sample includes periods of economic expansion, market downturns, the COVID-19 pandemic, inflationary pressures, and changing monetary policy. 
These different market environments provide a useful setting for evaluating portfolio diversification and risk-adjusted performance.

The 16-year sample also provides sufficient historical observations to estimate asset correlations, expected returns, and covariance matrices while allowing for out-of-sample portfolio testing.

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

## Financial Visualizations

### ETF Correlation Heatmap

![Correlation Heatmap](figures/correlation_heatmap.png)

### Cumulative Portfolio Performance

![Cumulative Returns](figures/cumulative_returns.png)

### Portfolio Drawdowns

![Portfolio Drawdowns](figures/portfolio_drawdowns.png)

### Risk-Return Comparison

![Risk Return](figures/risk_return.png)
### Robustness and Statistical Inference

To evaluate the reliability of the empirical findings, additional robustness analyses are conducted.

#### Estimation Window Sensitivity

Alternative rolling estimation windows of 36, 60, and 84 months are examined to determine whether portfolio performance depends on the amount of historical data used to estimate expected returns and covariance matrices.
All estimation windows are evaluated over the same out-of-sample testing period.

#### Moving-Block Bootstrap

A paired moving-block bootstrap is conducted using 5,000 replications and six-month blocks of monthly portfolio returns.
The methodology estimates individual 95% confidence intervals for differences in portfolio volatility and Sharpe ratios.
Matched observations are resampled across portfolios to preserve contemporaneous relationships between portfolio returns. Block resampling partially preserves serial dependence within the return series.

A fixed random seed of 42 is used to ensure reproducibility.

#### Market Stress Analysis

Portfolio performance is evaluated during the February–March 2020 COVID-19 market decline and the 2022 monetary tightening environment. Cumulative returns and maximum drawdowns are compared to evaluate historical downside protection during these selected market environments.

#### Transaction Cost Sensitivity

Portfolio performance is evaluated under transaction cost assumptions of 0, 5, 10, and 25 basis points per dollar traded. This analysis determines whether the potential benefits of portfolio optimization remain economically meaningful after implementation costs.

#### Investor Utility

Mean-variance certainty-equivalent returns are calculated using risk-aversion coefficients of 1, 3, 5, and 10. This allows the project to evaluate portfolio preferences across different illustrative levels of investor risk aversion.

## Full Research Report

The complete empirical findings, economic interpretation, practical financial applications, robustness analysis, limitations, and conclusions are available in the [Full Research Report](report.md).

