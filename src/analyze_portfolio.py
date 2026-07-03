"""
Reproduce the processed tables and charts for the Active Portfolio Management project.
Run from the repository root:
    python src/analyze_portfolio.py
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA_RAW = ROOT / "data" / "raw"
DATA_PROCESSED = ROOT / "data" / "processed"
FIGURES = ROOT / "outputs" / "figures"
TABLES = ROOT / "outputs" / "tables"

for folder in [DATA_PROCESSED, FIGURES, TABLES]:
    folder.mkdir(parents=True, exist_ok=True)

def clean_total_return():
    raw = pd.read_excel(DATA_RAW / "total_return.xlsx", header=None)
    df = raw.iloc[4:, :5].copy()
    df.columns = ["day_of_week", "date", "portfolio_return_pct", "benchmark_return_pct", "active_return_pct"]
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    for col in ["portfolio_return_pct", "benchmark_return_pct", "active_return_pct"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    return df.dropna(subset=["date"]).reset_index(drop=True)

def main():
    total_return = clean_total_return()
    total_return.to_csv(DATA_PROCESSED / "total_return_clean.csv", index=False)
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.plot(total_return["date"], total_return["portfolio_return_pct"], label="Portfolio")
    ax.plot(total_return["date"], total_return["benchmark_return_pct"], label="Benchmark")
    ax.plot(total_return["date"], total_return["active_return_pct"], label="Active return", linewidth=1)
    ax.set_title("Portfolio vs Benchmark Total Return")
    ax.set_xlabel("Date")
    ax.set_ylabel("Return (%)")
    ax.legend()
    ax.grid(True, alpha=0.3)
    fig.autofmt_xdate()
    fig.tight_layout()
    fig.savefig(FIGURES / "portfolio_vs_benchmark_total_return.png", dpi=150)
    print("Analysis files refreshed.")

if __name__ == "__main__":
    main()
