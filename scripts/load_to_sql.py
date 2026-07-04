import sqlite3
import pandas as pd
from pathlib import Path

PROCESSED_PATH = Path("data/processed/layoffs_clean.csv")
DB_PATH = Path("db/layoffs.db")

def main():
    df = pd.read_csv(PROCESSED_PATH, parse_dates=["Date", "Date_Added"])

    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)

    df.to_sql("layoffs", conn, if_exists="replace", index=False)

    # Quick verification query
    count = conn.execute("SELECT COUNT(*) FROM layoffs").fetchone()[0]
    print(f"Loaded {count} rows into 'layoffs' table in {DB_PATH}")

    cols = conn.execute("PRAGMA table_info(layoffs)").fetchall()
    print("\nColumns in table:")
    for col in cols:
        print(f"  {col[1]} ({col[2]})")

    conn.close()

if __name__ == "__main__":
    main()