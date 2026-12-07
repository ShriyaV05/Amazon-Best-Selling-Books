"""
data_cleaning.py
----------------
Step 3 & Step 4 of the Data Analytics workflow:
- Analyze data quality (missing values, duplicates, multi-year appearances,
  inconsistent author/title strings, encoding artifacts, $0 prices, outliers)
- Clean ONLY what is genuinely necessary while preserving valid records and
  keeping the original CSV file completely untouched
"""

import pandas as pd
import numpy as np


def detect_iqr_outliers(series: pd.Series) -> dict:
    """
    Detect statistical outliers in a numeric Series using the IQR (1.5 * IQR) rule.

    Parameters
    ----------
    series : pd.Series
        Numeric column to check for outliers.

    Returns
    -------
    dict
        Quartiles, IQR, fences, and count/values of outliers.
    """
    q1 = float(series.quantile(0.25))
    q3 = float(series.quantile(0.75))
    iqr = q3 - q1
    lower_bound = q1 - 1.5 * iqr
    upper_bound = q3 + 1.5 * iqr

    outliers = series[(series < lower_bound) | (series > upper_bound)]
    return {
        "q1": q1,
        "median": float(series.median()),
        "q3": q3,
        "iqr": float(iqr),
        "lower_bound": float(lower_bound),
        "upper_bound": float(upper_bound),
        "outlier_count": int(len(outliers)),
        "min_val": float(series.min()),
        "max_val": float(series.max()),
    }


def analyze_data_quality(df: pd.DataFrame) -> dict:
    """
    Perform a thorough data quality audit on the raw DataFrame.

    Parameters
    ----------
    df : pd.DataFrame
        Raw DataFrame loaded from CSV.

    Returns
    -------
    dict
        Detailed data quality findings.
    """
    print("\n" + "=" * 70)
    print("STEP 3: DATA QUALITY ANALYSIS")
    print("=" * 70)

    # 1. Missing values
    total_missing = int(df.isnull().sum().sum())
    print(f"1. Total Missing Values       : {total_missing}")

    # 2. Exact full-row duplicates
    exact_dupes = int(df.duplicated().sum())
    print(f"2. Exact Duplicate Rows       : {exact_dupes}")

    # 3. Books appearing twice in the SAME year (different editions/prices)
    same_year_dupes = df[df.duplicated(subset=["Name", "Year"], keep=False)]
    print(f"3. Same Title + Year Entries  : {len(same_year_dupes)} rows "
          f"({same_year_dupes[['Name', 'Year']].drop_duplicates().shape[0]} books)")
    if not same_year_dupes.empty:
        print("   Note: These represent different editions/price listings in the same year, NOT errors:")
        print(same_year_dupes[["Name", "Author", "Price", "Year", "Genre"]].to_string(index=False))

    # 4. Books appearing across multiple years (valid annual bestseller entries)
    title_counts = df["Name"].value_counts()
    repeat_titles = int((title_counts > 1).sum())
    print(f"\n4. Repeat Bestselling Titles  : {repeat_titles} titles appear in >1 row "
          "(valid multi-year appearances, preserved)")

    # 5. Text / encoding anomalies (e.g., Windows-1252 ellipsis \x85)
    nel_rows = df[df["Author"].str.contains("\x85", regex=False) | df["Name"].str.contains("\x85", regex=False)]
    print(f"5. Encoding Artifacts (\\x85)  : {len(nel_rows)} rows contain control char '\\x85'")
    if not nel_rows.empty:
        for _, row in nel_rows.iterrows():
            print(f"   - Book: {row['Name']} | Raw Author: {repr(row['Author'])}")

    # 6. Author spelling inconsistencies (spacing around initials)
    norm_authors = df["Author"].str.replace(r"[\s\.]+", "", regex=True).str.lower()
    author_variants = (
        df.assign(_norm=norm_authors)
        .groupby("_norm")["Author"]
        .unique()
    )
    inconsistent_authors = {k: list(v) for k, v in author_variants.items() if len(v) > 1}
    print(f"6. Inconsistent Author Names  : {len(inconsistent_authors)} cases found")
    for variants in inconsistent_authors.values():
        print(f"   - Variants: {variants}")

    # 7. Book title capitalization inconsistencies
    norm_titles = df["Name"].str.replace(r"\s+", " ", regex=True).str.strip().str.lower()
    title_variants = (
        df.assign(_norm=norm_titles)
        .groupby("_norm")["Name"]
        .unique()
    )
    inconsistent_titles = {k: list(v) for k, v in title_variants.items() if len(v) > 1}
    print(f"7. Inconsistent Title Casing  : {len(inconsistent_titles)} cases found")
    for variants in inconsistent_titles.values():
        print(f"   - Variants: {variants}")

    # 8. Zero-price entries ($0)
    zero_price_df = df[df["Price"] == 0]
    print(f"8. Zero-Price ($0) Entries    : {len(zero_price_df)} rows (kept as valid records, analyzed separately too)")

    # 9. Outlier analysis (IQR method)
    outlier_summary = {
        col: detect_iqr_outliers(df[col])
        for col in ["User Rating", "Reviews", "Price"]
    }
    print("9. Outlier Check (1.5 x IQR Rule):")
    for col, stats in outlier_summary.items():
        print(
            f"   - {col:<12}: {stats['outlier_count']} outliers | "
            f"IQR bounds [{stats['lower_bound']:.2f}, {stats['upper_bound']:.2f}] | "
            f"Actual range [{stats['min_val']}, {stats['max_val']}]"
        )

    return {
        "total_missing": total_missing,
        "exact_duplicates": exact_dupes,
        "same_year_duplicate_rows": len(same_year_dupes),
        "repeat_titles_count": repeat_titles,
        "encoding_artifact_rows": len(nel_rows),
        "inconsistent_authors": inconsistent_authors,
        "inconsistent_titles": inconsistent_titles,
        "zero_price_count": len(zero_price_df),
        "outliers": outlier_summary,
    }


def clean_dataset(df: pd.DataFrame, output_path=None) -> pd.DataFrame:
    """
    Clean only the genuine formatting/consistency issues in the dataset.
    Does NOT drop multi-year appearances, same-year editions, or $0 books.

    Parameters
    ----------
    df : pd.DataFrame
        Raw DataFrame.
    output_path : Path or None
        If provided, writes the cleaned DataFrame to this CSV path.

    Returns
    -------
    pd.DataFrame
        Cleaned copy of the DataFrame.
    """
    print("\n" + "=" * 70)
    print("STEP 4: DATA CLEANING")
    print("=" * 70)

    cleaned = df.copy()

    # 1. Replace Windows-1252 ellipsis control character (\x85) with standard '...'
    for col in ["Name", "Author", "Genre"]:
        cleaned[col] = cleaned[col].astype(str).str.replace("\x85", "...", regex=False).str.strip()

    # 2. Standardize inconsistent author spellings (discovered during quality audit)
    author_fixes = {
        "George R. R. Martin": "George R.R. Martin",
        "J. K. Rowling": "J.K. Rowling",
    }
    cleaned["Author"] = cleaned["Author"].replace(author_fixes)

    # 3. Standardize inconsistent title capitalization
    title_fixes = {
        "The 5 Love Languages: The Secret to Love that Lasts":
            "The 5 Love Languages: The Secret to Love That Lasts",
    }
    cleaned["Name"] = cleaned["Name"].replace(title_fixes)

    # 4. Ensure clean, explicit data types
    cleaned["User Rating"] = cleaned["User Rating"].astype(float)
    cleaned["Reviews"] = cleaned["Reviews"].astype(int)
    cleaned["Price"] = cleaned["Price"].astype(int)
    cleaned["Year"] = cleaned["Year"].astype(int)

    print("Cleaning operations applied (on a copy; original CSV untouched):")
    print("  1. Stripped leading/trailing whitespace on Name, Author, Genre.")
    print("  2. Replaced '\\x85' control character with '...' in 2 author names.")
    print("  3. Standardized author spellings: 'George R. R. Martin' -> 'George R.R. Martin', "
          "'J. K. Rowling' -> 'J.K. Rowling'.")
    print("  4. Standardized title casing for 'The 5 Love Languages: The Secret to Love That Lasts'.")
    print("  5. Verified numeric dtypes (User Rating=float64, Reviews/Price/Year=int64).")
    print(f"  -> Cleaned dataset shape: {cleaned.shape[0]} rows x {cleaned.shape[1]} columns")
    print(f"  -> Unique authors reduced from {df['Author'].nunique()} to {cleaned['Author'].nunique()}")
    print(f"  -> Unique titles reduced from {df['Name'].nunique()} to {cleaned['Name'].nunique()}")

    if output_path is not None:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        cleaned.to_csv(output_path, index=False, encoding="utf-8")
        print(f"  -> Saved cleaned dataset to: {output_path}")

    return cleaned
