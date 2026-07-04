import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

OUTPUT_DIR = Path("output")
CHARTS_DIR = OUTPUT_DIR / "charts"
CHARTS_DIR.mkdir(parents=True, exist_ok=True)

sns.set_style("whitegrid")
plt.rcParams["figure.dpi"] = 120

def chart_quarterly_trend():
    df = pd.read_csv(OUTPUT_DIR / "layoffs_by_quarter.csv")

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(df["Quarter"], df["total_laid_off"], marker="o", linewidth=2, color="#D85A30")
    ax.set_title("Tech layoffs by quarter (2020-2024)", fontsize=13, weight="medium")
    ax.set_xlabel("")
    ax.set_ylabel("Total employees laid off")
    ax.tick_params(axis="x", rotation=45)
    fig.tight_layout()
    fig.savefig(CHARTS_DIR / "quarterly_trend.png")
    plt.close(fig)
    print("Saved quarterly_trend.png")

def chart_top_companies():
    df = pd.read_csv(OUTPUT_DIR / "top_companies_by_headcount.csv")
    df = df.sort_values("Laid_Off_Count")

    fig, ax = plt.subplots(figsize=(9, 6))
    ax.barh(df["Company"], df["Laid_Off_Count"], color="#378ADD")
    ax.set_title("Top 15 companies by employees laid off", fontsize=13, weight="medium")
    ax.set_xlabel("Employees laid off")
    fig.tight_layout()
    fig.savefig(CHARTS_DIR / "top_companies.png")
    plt.close(fig)
    print("Saved top_companies.png")

def chart_industry_breakdown():
    df = pd.read_csv(OUTPUT_DIR / "industry_breakdown.csv")
    df = df.head(10).sort_values("total_laid_off")

    fig, ax = plt.subplots(figsize=(9, 6))
    ax.barh(df["Industry"], df["total_laid_off"], color="#639922")
    ax.set_title("Top 10 industries by total layoffs", fontsize=13, weight="medium")
    ax.set_xlabel("Total employees laid off")
    fig.tight_layout()
    fig.savefig(CHARTS_DIR / "industry_breakdown.png")
    plt.close(fig)
    print("Saved industry_breakdown.png")

def main():
    chart_quarterly_trend()
    chart_top_companies()
    chart_industry_breakdown()
    print(f"\nAll charts saved to {CHARTS_DIR}")

if __name__ == "__main__":
    main()