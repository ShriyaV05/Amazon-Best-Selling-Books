"""
eda_analysis.py
---------------
Steps 5, 6, and 7 of the Data Analytics workflow:
- Exploratory Data Analysis (EDA)
- Statistical Analysis (central tendency, dispersion, skewness, correlations)
- Group-wise Analysis (by Genre, Year, Author, Book)
- Answers all 10 analytical questions using actual dataset values
"""

from pathlib import Path
import numpy as np
import pandas as pd


def compute_statistical_summary(df: pd.DataFrame) -> pd.DataFrame:
    """
    Compute detailed descriptive statistics for numeric columns using Pandas and NumPy.
    """
    numeric_cols = ["User Rating", "Reviews", "Price"]
    rows = []
    for col in numeric_cols:
        series = df[col]
        q1 = float(np.percentile(series, 25))
        q3 = float(np.percentile(series, 75))
        rows.append({
            "Feature": col,
            "Count": int(series.count()),
            "Mean": round(float(np.mean(series)), 3),
            "Median": round(float(np.median(series)), 3),
            "Mode": round(float(series.mode().iloc[0]), 3),
            "Std Dev": round(float(np.std(series, ddof=1)), 3),
            "Variance": round(float(np.var(series, ddof=1)), 3),
            "Skewness": round(float(series.skew()), 3),
            "Min": float(np.min(series)),
            "Q1 (25%)": round(q1, 3),
            "Q3 (75%)": round(q3, 3),
            "IQR": round(q3 - q1, 3),
            "Max": float(np.max(series)),
        })
    return pd.DataFrame(rows)


def run_eda_and_questions(df: pd.DataFrame, tables_dir: Path | None = None) -> dict:
    """
    Run full EDA, statistical analysis, group-wise analysis, and answer the 10
    analytical questions. Saves clean summary tables as CSVs if tables_dir is provided.
    """
    if tables_dir is not None:
        tables_dir.mkdir(parents=True, exist_ok=True)

    print("\n" + "=" * 70)
    print("STEPS 5, 6 & 7: EXPLORATORY, STATISTICAL & GROUP-WISE ANALYSIS")
    print("=" * 70)

    unique_books = df["Name"].nunique()
    unique_authors = df["Author"].nunique()
    year_min, year_max = int(df["Year"].min()), int(df["Year"].max())
    print(f"Total Bestseller Entries : {len(df)}")
    print(f"Unique Book Titles       : {unique_books}")
    print(f"Unique Authors           : {unique_authors}")
    print(f"Year Span                : {year_min} - {year_max} ({df['Year'].nunique()} years)")

    # --- Statistical Summary ---
    stats_df = compute_statistical_summary(df)
    print("\n--- Statistical Summary (All 550 Entries) ---")
    print(stats_df.to_string(index=False))

    # Correlations (Pearson and Spearman)
    corr_cols = ["User Rating", "Reviews", "Price", "Year"]
    pearson_corr = df[corr_cols].corr(method="pearson").round(4)
    spearman_corr = df[corr_cols].corr(method="spearman").round(4)
    print("\n--- Pearson Correlation Matrix ---")
    print(pearson_corr.to_string())
    print("\n--- Spearman Rank Correlation Matrix ---")
    print(spearman_corr.to_string())

    # ------------------------------------------------------------------
    # Q1: Which authors appear most frequently in the bestseller dataset?
    # ------------------------------------------------------------------
    top_authors = (
        df.groupby("Author")
        .agg(
            Appearances=("Name", "count"),
            Unique_Books=("Name", "nunique"),
            Avg_Rating=("User Rating", "mean"),
            Avg_Price=("Price", "mean"),
            Total_Reviews_Sum=("Reviews", "sum"),
        )
        .sort_values(by=["Appearances", "Unique_Books", "Avg_Rating"], ascending=[False, False, False])
        .reset_index()
    )
    top_authors["Avg_Rating"] = top_authors["Avg_Rating"].round(3)
    top_authors["Avg_Price"] = top_authors["Avg_Price"].round(2)
    print("\n[Q1] Top 10 Most Frequent Authors (by Bestseller Appearances):")
    print(top_authors.head(10).to_string(index=False))

    # ------------------------------------------------------------------
    # Q2: Which genre has more entries?
    # ------------------------------------------------------------------
    genre_summary = (
        df.groupby("Genre")
        .agg(
            Total_Entries=("Name", "count"),
            Unique_Titles=("Name", "nunique"),
            Unique_Authors=("Author", "nunique"),
            Avg_Rating=("User Rating", "mean"),
            Median_Rating=("User Rating", "median"),
            Avg_Reviews=("Reviews", "mean"),
            Median_Reviews=("Reviews", "median"),
            Avg_Price=("Price", "mean"),
            Median_Price=("Price", "median"),
        )
        .reset_index()
    )
    genre_summary["Share_Pct"] = (genre_summary["Total_Entries"] / len(df) * 100).round(2)
    for col in ["Avg_Rating", "Avg_Reviews", "Avg_Price"]:
        genre_summary[col] = genre_summary[col].round(2)
    print("\n[Q2 & Q7] Genre Comparison (Entries, Ratings, Reviews & Prices):")
    print(genre_summary.to_string(index=False))

    # ------------------------------------------------------------------
    # Q3: What is the average, median and distribution of book prices?
    # ------------------------------------------------------------------
    paid_books = df[df["Price"] > 0]
    price_bins = pd.cut(
        df["Price"],
        bins=[-1, 0, 10, 20, 30, 200],
        labels=["$0 (Free/Promo)", "$1 - $10", "$11 - $20", "$21 - $30", "Above $30"],
    )
    price_dist = price_bins.value_counts().sort_index().reset_index()
    price_dist.columns = ["Price_Tier", "Count"]
    price_dist["Share_Pct"] = (price_dist["Count"] / len(df) * 100).round(2)

    print("\n[Q3] Price Distribution Summary:")
    print(
        f"  All Books (n={len(df)})  -> Mean: ${df['Price'].mean():.2f}, "
        f"Median: ${df['Price'].median():.2f}, Mode: ${df['Price'].mode().iloc[0]}, "
        f"Std: ${df['Price'].std():.2f}, Range: ${df['Price'].min()} - ${df['Price'].max()}"
    )
    print(
        f"  Paid Only (n={len(paid_books)}) -> Mean: ${paid_books['Price'].mean():.2f}, "
        f"Median: ${paid_books['Price'].median():.2f}, "
        f"Range: ${paid_books['Price'].min()} - ${paid_books['Price'].max()}"
    )
    print(price_dist.to_string(index=False))

    # ------------------------------------------------------------------
    # Q4: Which books have the highest user ratings?
    # ------------------------------------------------------------------
    max_rating = float(df["User Rating"].max())
    highest_rated = (
        df[df["User Rating"] == max_rating]
        .groupby(["Name", "Author", "Genre"])
        .agg(
            Appearances=("Year", "count"),
            Years=("Year", lambda s: ", ".join(map(str, sorted(s)))),
            Max_Reviews=("Reviews", "max"),
            Avg_Price=("Price", "mean"),
        )
        .sort_values(by=["Appearances", "Max_Reviews"], ascending=[False, False])
        .reset_index()
    )
    highest_rated["Avg_Price"] = highest_rated["Avg_Price"].round(2)
    print(f"\n[Q4] Books with Highest User Rating ({max_rating} / 5.0) — "
          f"{len(highest_rated)} unique titles ({int((df['User Rating'] == max_rating).sum())} entries):")
    print(highest_rated.to_string(index=False))

    # ------------------------------------------------------------------
    # Q5: Which books have the highest review counts?
    # ------------------------------------------------------------------
    # Note: A book appearing across multiple years carries its cumulative Amazon review count
    # in the dataset, so grouping by Name+Author+Genre with max(Reviews) avoids double-counting.
    top_reviewed_books = (
        df.groupby(["Name", "Author", "Genre"])
        .agg(
            Max_Reviews=("Reviews", "max"),
            User_Rating=("User Rating", "mean"),
            Appearances=("Year", "count"),
            Years=("Year", lambda s: ", ".join(map(str, sorted(s)))),
            Avg_Price=("Price", "mean"),
        )
        .sort_values(by="Max_Reviews", ascending=False)
        .reset_index()
    )
    top_reviewed_books["User_Rating"] = top_reviewed_books["User_Rating"].round(2)
    top_reviewed_books["Avg_Price"] = top_reviewed_books["Avg_Price"].round(2)
    print("\n[Q5] Top 10 Unique Books by Highest Review Count (Note: Reviews != Sales):")
    print(top_reviewed_books.head(10).to_string(index=False))

    # ------------------------------------------------------------------
    # Q6: Is there a relationship between ratings and reviews?
    # ------------------------------------------------------------------
    r_pearson = float(pearson_corr.loc["User Rating", "Reviews"])
    r_spearman = float(spearman_corr.loc["User Rating", "Reviews"])
    rating_vs_reviews = (
        df.groupby("User Rating")
        .agg(
            Entries=("Name", "count"),
            Mean_Reviews=("Reviews", "mean"),
            Median_Reviews=("Reviews", "median"),
        )
        .reset_index()
        .sort_values("User Rating", ascending=False)
    )
    rating_vs_reviews["Mean_Reviews"] = rating_vs_reviews["Mean_Reviews"].round(1)
    print(f"\n[Q6] Relationship Between User Rating and Reviews:")
    print(f"  Pearson r  = {r_pearson:.4f}")
    print(f"  Spearman rho = {r_spearman:.4f}")
    print(rating_vs_reviews.to_string(index=False))

    # ------------------------------------------------------------------
    # Q7: How do prices differ between Fiction and Non Fiction?
    # ------------------------------------------------------------------
    price_by_genre = (
        df.groupby("Genre")["Price"]
        .agg(["count", "mean", "median", "std", "min",
              ("q1", lambda s: s.quantile(0.25)),
              ("q3", lambda s: s.quantile(0.75)),
              "max"])
        .reset_index()
    )
    for col in ["mean", "std"]:
        price_by_genre[col] = price_by_genre[col].round(2)
    print("\n[Q7] Detailed Price Comparison by Genre:")
    print(price_by_genre.to_string(index=False))

    # ------------------------------------------------------------------
    # Q8: Which authors have the highest average ratings?
    # ------------------------------------------------------------------
    author_ratings_all = (
        df.groupby("Author")
        .agg(
            Appearances=("Name", "count"),
            Unique_Books=("Name", "nunique"),
            Avg_Rating=("User Rating", "mean"),
            Max_Reviews=("Reviews", "max"),
        )
        .sort_values(by=["Avg_Rating", "Appearances", "Max_Reviews"], ascending=[False, False, False])
        .reset_index()
    )
    author_ratings_all["Avg_Rating"] = author_ratings_all["Avg_Rating"].round(3)
    author_ratings_3plus = author_ratings_all[author_ratings_all["Appearances"] >= 3].copy()

    print("\n[Q8a] Authors with Highest Average Rating (All Authors — Top 15):")
    print(author_ratings_all.head(15).to_string(index=False))
    print("\n[Q8b] Authors with Highest Average Rating (Minimum 3 Bestseller Appearances — Top 10):")
    print(author_ratings_3plus.head(10).to_string(index=False))

    # ------------------------------------------------------------------
    # Q9: How do bestseller entries and ratings vary across years?
    # ------------------------------------------------------------------
    yearly_summary = (
        df.groupby("Year")
        .agg(
            Total_Entries=("Name", "count"),
            Fiction_Count=("Genre", lambda s: int((s == "Fiction").sum())),
            NonFiction_Count=("Genre", lambda s: int((s == "Non Fiction").sum())),
            Avg_Rating=("User Rating", "mean"),
            Median_Rating=("User Rating", "median"),
            Avg_Price=("Price", "mean"),
            Median_Price=("Price", "median"),
            Avg_Reviews=("Reviews", "mean"),
            Median_Reviews=("Reviews", "median"),
        )
        .reset_index()
    )
    yearly_summary["Avg_Rating"] = yearly_summary["Avg_Rating"].round(3)
    yearly_summary["Avg_Price"] = yearly_summary["Avg_Price"].round(2)
    yearly_summary["Avg_Reviews"] = yearly_summary["Avg_Reviews"].round(1)
    print("\n[Q9] Year-by-Year Summary (2009 - 2019):")
    print(yearly_summary.to_string(index=False))

    # ------------------------------------------------------------------
    # Q10: Unusual values, repeat titles, and outliers
    # ------------------------------------------------------------------
    repeat_books = (
        df.groupby(["Name", "Author", "Genre"])
        .agg(
            Appearances=("Year", "count"),
            Min_Year=("Year", "min"),
            Max_Year=("Year", "max"),
            Avg_Rating=("User Rating", "mean"),
            Min_Price=("Price", "min"),
            Max_Price=("Price", "max"),
        )
        .sort_values(by="Appearances", ascending=False)
        .reset_index()
    )
    print("\n[Q10a] Top 10 Longest-Running Repeat Bestselling Titles:")
    print(repeat_books.head(10).to_string(index=False))

    expensive_outliers = df[df["Price"] > 30][["Name", "Author", "Price", "Year", "Genre"]].sort_values(
        by="Price", ascending=False
    )
    low_rating_outliers = df[df["User Rating"] < 4.0][["Name", "Author", "User Rating", "Reviews", "Price", "Year", "Genre"]].sort_values(
        by="User Rating"
    )
    print("\n[Q10b] High-Price Outliers (Price > $30):")
    print(expensive_outliers.to_string(index=False))
    print("\n[Q10c] Lowest-Rated Entries (User Rating < 4.0):")
    print(low_rating_outliers.to_string(index=False))

    # Save summary CSV tables
    if tables_dir is not None:
        stats_df.to_csv(tables_dir / "statistical_summary.csv", index=False)
        pearson_corr.to_csv(tables_dir / "pearson_correlation.csv")
        spearman_corr.to_csv(tables_dir / "spearman_correlation.csv")
        top_authors.to_csv(tables_dir / "top_authors.csv", index=False)
        genre_summary.to_csv(tables_dir / "genre_summary.csv", index=False)
        price_dist.to_csv(tables_dir / "price_distribution.csv", index=False)
        highest_rated.to_csv(tables_dir / "highest_rated_books.csv", index=False)
        top_reviewed_books.to_csv(tables_dir / "top_reviewed_books.csv", index=False)
        yearly_summary.to_csv(tables_dir / "yearly_summary.csv", index=False)
        author_ratings_3plus.to_csv(tables_dir / "top_authors_3plus_appearances.csv", index=False)
        repeat_books.to_csv(tables_dir / "repeat_bestselling_books.csv", index=False)
        print(f"\nSaved summary CSV tables to: {tables_dir}")

    return {
        "stats": stats_df,
        "pearson_corr": pearson_corr,
        "spearman_corr": spearman_corr,
        "top_authors": top_authors,
        "genre_summary": genre_summary,
        "price_dist": price_dist,
        "highest_rated": highest_rated,
        "top_reviewed_books": top_reviewed_books,
        "rating_vs_reviews": rating_vs_reviews,
        "price_by_genre": price_by_genre,
        "author_ratings_all": author_ratings_all,
        "author_ratings_3plus": author_ratings_3plus,
        "yearly_summary": yearly_summary,
        "repeat_books": repeat_books,
        "expensive_outliers": expensive_outliers,
        "low_rating_outliers": low_rating_outliers,
    }
