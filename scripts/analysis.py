import sqlite3
import pandas as pd
from pathlib import Path

DB_PATH = Path("db/layoffs.db")
OUTPUT_DIR = Path("output")

QUERIES = {
    "layoffs_by_quarter": """
        SELECT
            Quarter,
            COUNT(*) AS layoff_events,
            SUM(Laid_Off_Count) AS total_laid_off
        FROM layoffs
        WHERE Has_Headcount = 1
        GROUP BY Quarter
        ORDER BY Quarter;
    """,

    "top_companies_by_headcount": """
        SELECT
            Company,
            Industry,
            Country,
            Laid_Off_Count,
            Date
        FROM layoffs
        WHERE Has_Headcount = 1
        ORDER BY Laid_Off_Count DESC
        LIMIT 15;
    """,

    "industry_breakdown": """
        SELECT
            Industry,
            COUNT(*) AS layoff_events,
            SUM(Laid_Off_Count) AS total_laid_off,
            ROUND(AVG(Laid_Off_Count), 0) AS avg_per_event
        FROM layoffs
        WHERE Has_Headcount = 1
        GROUP BY Industry
        ORDER BY total_laid_off DESC
        LIMIT 15;
    """,

    "country_breakdown": """
        SELECT
            Country,
            COUNT(*) AS layoff_events,
            SUM(Laid_Off_Count) AS total_laid_off
        FROM layoffs
        WHERE Has_Headcount = 1
        GROUP BY Country
        ORDER BY total_laid_off DESC
        LIMIT 15;
    """,
}

def main():
    conn = sqlite3.connect(DB_PATH)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    for name, query in QUERIES.items():
        df = pd.read_sql_query(query, conn)
        print(f"\n=== {name} ===")
        print(df.to_string(index=False))

        out_path = OUTPUT_DIR / f"{name}.csv"
        df.to_csv(out_path, index=False)
        print(f"Saved to {out_path}")

    conn.close()

if __name__ == "__main__":
    main()