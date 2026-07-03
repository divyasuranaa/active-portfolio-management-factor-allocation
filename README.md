# Active Portfolio Management: Factor Allocation and Risk Analysis

This repository presents a financial analysis project focused on active portfolio construction, performance attribution, tracking error, and downside risk. It is designed for Financial Analyst, Investment Analyst, Portfolio Analyst, Risk Analyst, and Equity Research applications.

## Project overview

The project builds and evaluates a EUR 1 billion actively managed European equity portfolio across 11 GICS industries. The portfolio is benchmarked against the MSCI Europe Index over the period 31 December 2024 to 30 June 2025.

The active strategy overweights industries supported by macroeconomic and sector analysis:

- Financials
- Information Technology
- Industrials
- Health Care
- Energy

The analysis compares portfolio performance against the benchmark, evaluates active return drivers, decomposes risk, and reviews downside exposure using VaR and CVaR.

## Key results

| Area | Result |
| --- | --- |
| Portfolio return | 9.28% |
| Benchmark return | 9.17% |
| Active return | 0.12% |
| Portfolio total risk | 13.69% |
| Active risk | 1.01% |
| Main active risk driver | Information Technology overweight |
| Positive contributor | Energy relative outperformance |
| Weak contributor | Information Technology relative underperformance |

## Why this project is relevant for Financial Analyst roles

This project demonstrates the ability to:

- Build a portfolio using macroeconomic and sector research
- Compare portfolio weights against a market benchmark
- Analyse active returns and tracking error
- Conduct performance attribution by allocation and selection effect
- Interpret portfolio risk, factor exposure, VaR, CVaR, and downside risk
- Convert Excel and Bloomberg style outputs into clean tables and visuals
- Communicate investment conclusions in a clear, professional format

## Repository structure

```text
active-portfolio-management-factor-allocation/
├── data/
│   ├── raw/                 # Original Excel and CSV inputs
│   └── processed/           # Cleaned data used for outputs
├── docs/                    # Project summary and LinkedIn notes
├── outputs/
│   ├── figures/             # Charts and screenshots for GitHub or LinkedIn
│   └── tables/              # Final CSV summary tables
├── src/                     # Python analysis script
├── README.md
├── requirements.txt
└── .gitignore
```

## Output visuals

### Portfolio vs benchmark total return

![Portfolio vs benchmark total return](outputs/figures/portfolio_vs_benchmark_total_return.png)

### Industry weights comparison

![Industry weights comparison](outputs/figures/industry_weights_comparison.png)

### Performance attribution by industry

![Performance attribution by industry](outputs/figures/performance_attribution_by_industry.png)

### Active risk by sector

![Active risk by sector](outputs/figures/active_risk_by_sector.png)

### Sector VaR

![Sector VaR](outputs/figures/sector_var.png)

## Tools used

- Excel
- Python
- pandas
- matplotlib
- Bloomberg style portfolio analytics outputs
- Performance attribution
- Risk analytics

## Keywords for job applications

Financial Analyst, Investment Analyst, Portfolio Analyst, Risk Analyst, Equity Research, Asset Management, Active Portfolio Management, Performance Attribution, Portfolio Construction, Factor Allocation, Tracking Error, Active Risk, VaR, CVaR, Sharpe Ratio, Information Ratio, MSCI Europe, GICS Sectors, Bloomberg, Excel, Python, Data Analysis, Financial Modelling.

## How to run

Install the required libraries:

```bash
pip install -r requirements.txt
```

Run the analysis script:

```bash
python src/analyze_portfolio.py
```

## Suggested LinkedIn description

Built an active portfolio management project analysing a EUR 1 billion European equity portfolio benchmarked against the MSCI Europe Index. The project includes sector allocation, portfolio construction, performance attribution, active risk, tracking error, VaR, CVaR, and downside risk analysis using Excel, Python, and Bloomberg style analytics outputs.
