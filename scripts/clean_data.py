import pandas as pd
from pathlib import Path

# ---- Paths ----
RAW_PATH = Path("data/raw/layoffs_raw.csv")
PROCESSED_PATH = Path("data/processed/layoffs_clean.csv")

def load_data(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path)
    print(f"Loaded {len(df)} rows, {len(df.columns)} columns")
    return df

def clean_dates(df: pd.DataFrame) -> pd.DataFrame:
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df["Date_Added"] = pd.to_datetime(df["Date_Added"], errors="coerce")

    # Rows with no usable layoff date are useless for trend analysis — drop them
    before = len(df)
    df = df.dropna(subset=["Date"])
    print(f"Dropped {before - len(df)} rows with invalid/missing Date")

    # Derived time fields we'll need for SQL grouping later
    df["Year"] = df["Date"].dt.year
    df["Quarter"] = df["Date"].dt.to_period("Q").astype(str)
    df["Month"] = df["Date"].dt.to_period("M").astype(str)
    return df

def clean_numeric_fields(df: pd.DataFrame) -> pd.DataFrame:
    # Keep missing values as NaN rather than 0 — a 0 would falsely mean
    # "zero people laid off" instead of "unknown"
    df["Laid_Off_Count"] = pd.to_numeric(df["Laid_Off_Count"], errors="coerce")
    df["Percentage"] = pd.to_numeric(df["Percentage"], errors="coerce")
    df["Funds_Raised"] = pd.to_numeric(df["Funds_Raised"], errors="coerce")

    # Flag column: True if we have a real headcount, useful later for
    # filtering out rows when summing total impact
    df["Has_Headcount"] = df["Laid_Off_Count"].notna()
    return df

def clean_text_fields(df: pd.DataFrame) -> pd.DataFrame:
    text_cols = ["Company", "Location_HQ", "Industry", "Stage", "Country"]
    for col in text_cols:
        df[col] = df[col].astype(str).str.strip()
        df[col] = df[col].replace({"nan": "Unknown", "": "Unknown"})

    # Standardize casing so "fintech" and "Fintech" don't get split into
    # two separate groups later
    df["Industry"] = df["Industry"].str.title()
    df["Country"] = df["Country"].str.title()
    return df

def remove_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    before = len(df)
    df = df.drop_duplicates(subset=["Company", "Date", "Laid_Off_Count"])
    print(f"Dropped {before - len(df)} duplicate rows")
    return df

def main():
    df = load_data(RAW_PATH)
    df = clean_dates(df)
    df = clean_numeric_fields(df)
    df = clean_text_fields(df)
    df = remove_duplicates(df)

    PROCESSED_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(PROCESSED_PATH, index=False)
    print(f"\nSaved cleaned data to {PROCESSED_PATH}")
    print(f"Final shape: {df.shape[0]} rows, {df.shape[1]} columns")
    print(f"\nColumns: {list(df.columns)}")

if __name__ == "__main__":
    main()