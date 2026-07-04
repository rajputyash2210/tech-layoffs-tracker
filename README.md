# Tech Layoffs Trend Tracker (2020–2024)

A SQL + Python analysis of tech industry layoffs, examining trends by quarter,
company, industry, and country using a historical dataset sourced from layoffs.fyi.

## Problem

Tech layoffs surged in waves between 2020 and 2024, but public commentary is
mostly anecdotal. This project quantifies the trend: when layoffs peaked, which
companies and industries were hit hardest, and how the impact was distributed
globally.

## Data Source

Data originally compiled by **layoffs.fyi** (created by Roger Lee), tracking
tech and startup layoffs since the start of COVID-19. This project uses a
historical CSV snapshot of that dataset covering 2020–early 2024
(~3,480 layoff events after cleaning). Data is free to use with attribution
to layoffs.fyi.

## Tools

- **Python** (pandas) — data cleaning and transformation
- **SQL** (SQLite) — aggregation and trend queries
- **Python** (matplotlib, seaborn) — visualization
- **Excel** (openpyxl) — final business-facing summary workbook

## Workflow

1. `scripts/clean_data.py` — cleans raw CSV (dates, missing values, duplicates, text standardization)
2. `scripts/load_to_sql.py` — loads cleaned data into a local SQLite database
3. `scripts/analysis.py` — runs SQL queries: quarterly trend, top companies, industry & country breakdown
4. `scripts/visualize.py` — generates charts from query results
5. `scripts/build_excel.py` — assembles a multi-sheet Excel summary with embedded charts

## Key Findings

- **2023 Q1 was the peak of the tech layoff wave**, with ~167,500 employees
  laid off across 378 events — driven largely by Google, Meta, Amazon, and
  Microsoft cutting workforce in the same quarter.
- **2021 was the calmest period**, with layoff volume dropping over 90% from
  the 2020 pandemic peak before rising again through 2022–2023.
- **Retail and Consumer sectors saw the highest cumulative layoffs**, while
  **Hardware had the highest average layoffs per event** (~971 people per
  event), suggesting fewer but larger cuts in that sector.
- **The United States accounted for ~72% of total layoffs** in the dataset,
  with India a distant second at ~9%.

## Charts

![Quarterly Trend](output/charts/quarterly_trend.png)
![Top Companies](output/charts/top_companies.png)
![Industry Breakdown](output/charts/industry_breakdown.png)

## How to Run

\`\`\`bash
python -m venv venv
venv\Scripts\Activate.ps1        # Windows
pip install -r requirements.txt

python scripts/clean_data.py
python scripts/load_to_sql.py
python scripts/analysis.py
python scripts/visualize.py
python scripts/build_excel.py
\`\`\`

## Output

Final deliverable: `output/layoffs_summary.xlsx` — a 7-sheet workbook with
data tables and embedded charts.