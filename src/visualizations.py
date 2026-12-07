"""
visualizations.py
-----------------
Step 8 of the Data Analytics workflow:
- Create clear, well-labeled, beginner-friendly Matplotlib & Seaborn charts
- Save all charts as high-resolution PNG files in outputs/charts/
"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")  # Non-interactive backend so charts save cleanly in scripts
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd


# Set a clean, consistent visual style across all charts
sns.set_theme(style="whitegrid", context="notebook")
GENRE_PALETTE = {"Non Fiction": "#2B6CB0", "Fiction": "#DD6B20"}


def create_all_visualizations(df: pd.DataFrame, eda_results: dict, charts_dir: Path) -> list[Path]:
    """
    Generate and save 7 visualizations covering genre, authors, price, ratings,
    relationships, yearly trends, and correlations.

    Returns
    -------
    list[Path]
        Paths to all generated PNG chart files.
    """
    charts_dir.mkdir(parents=True, exist_ok=True)
    generated_files = []

    print("\n" + "=" * 70)
    print("STEP 8: GENERATING DATA VISUALIZATIONS")
    print("=" * 70)

    # ------------------------------------------------------------------
    # Chart 1: Genre Distribution (Entries vs Unique Titles)
    # ------------------------------------------------------------------
    genre_df = eda_results["genre_summary"]
    fig, ax = plt.subplots(figsize=(8, 5))
    x = range(len(genre_df))
    width = 0.35

    bars1 = ax.bar(
        [i - width / 2 for i in x],
        genre_df["Total_Entries"],
        width=width,
        label="Total Bestseller Entries (550)",
        color="#2B6CB0",
    )
    bars2 = ax.bar(
        [i + width / 2 for i in x],
        genre_df["Unique_Titles"],
        width=width,
        label="Unique Book Titles",
        color="#63B3ED",
    )

    for bar in bars1:
        h = bar.get_height()
        pct = h / len(df) * 100
        ax.text(bar.get_x() + bar.get_width() / 2, h + 5, f"{int(h)} ({pct:.1f}%)",
                ha="center", va="bottom", fontsize=10, fontweight="bold")
    for bar in bars2:
        h = bar.get_height()
        ax.text(bar.get_x() + bar.get_width() / 2, h + 5, f"{int(h)}",
                ha="center", va="bottom", fontsize=10)

    ax.set_xticks(list(x))
    ax.set_xticklabels(genre_df["Genre"], fontsize=11)
    ax.set_ylabel("Number of Books / Entries", fontsize=11)
    ax.set_title("Amazon Top 50 Bestsellers by Genre (2009–2019)", fontsize=13, fontweight="bold")
    ax.set_ylim(0, max(genre_df["Total_Entries"]) + 55)
    ax.legend()
    plt.tight_layout()

    p1 = charts_dir / "01_genre_distribution.png"
    fig.savefig(p1, dpi=200)
    plt.close(fig)
    generated_files.append(p1)

    # ------------------------------------------------------------------
    # Chart 2: Top 10 Most Frequent Authors
    # ------------------------------------------------------------------
    top10_authors = eda_results["top_authors"].head(10).iloc[::-1]
    fig, ax = plt.subplots(figsize=(10, 6))
    bars = ax.barh(top10_authors["Author"], top10_authors["Appearances"], color="#2F855A")

    for bar, (_, row) in zip(bars, top10_authors.iterrows()):
        w = bar.get_width()
        ax.text(
            w + 0.2,
            bar.get_y() + bar.get_height() / 2,
            f"{int(w)} entries ({int(row['Unique_Books'])} unique)",
            va="center",
            fontsize=9.5,
        )

    ax.set_xlabel("Number of Annual Top 50 Appearances (2009–2019)", fontsize=11)
    ax.set_ylabel("Author", fontsize=11)
    ax.set_title("Top 10 Most Frequent Authors in Amazon Bestsellers", fontsize=13, fontweight="bold")
    ax.set_xlim(0, top10_authors["Appearances"].max() + 4.5)
    plt.tight_layout()

    p2 = charts_dir / "02_top_10_authors.png"
    fig.savefig(p2, dpi=200)
    plt.close(fig)
    generated_files.append(p2)

    # ------------------------------------------------------------------
    # Chart 3: Price Distribution (Histogram + Genre Boxplot)
    # ------------------------------------------------------------------
    fig, axes = plt.subplots(1, 2, figsize=(13, 5))

    sns.histplot(df["Price"], bins=22, kde=True, color="#4C51BF", ax=axes[0])
    mean_price = df["Price"].mean()
    median_price = df["Price"].median()
    axes[0].axvline(mean_price, color="#E53E3E", linestyle="--", linewidth=2,
                    label=f"Mean: ${mean_price:.2f}")
    axes[0].axvline(median_price, color="#38A169", linestyle="-.", linewidth=2,
                    label=f"Median: ${median_price:.2f}")
    axes[0].set_title("Distribution of Book Prices (All 550 Entries)", fontsize=12, fontweight="bold")
    axes[0].set_xlabel("Price (USD)", fontsize=11)
    axes[0].set_ylabel("Number of Entries", fontsize=11)
    axes[0].legend()

    sns.boxplot(
        data=df,
        x="Genre",
        y="Price",
        hue="Genre",
        palette=GENRE_PALETTE,
        legend=False,
        ax=axes[1],
    )
    axes[1].set_title("Book Price Comparison by Genre (with Outliers)", fontsize=12, fontweight="bold")
    axes[1].set_xlabel("Genre", fontsize=11)
    axes[1].set_ylabel("Price (USD)", fontsize=11)

    plt.tight_layout()
    p3 = charts_dir / "03_price_distribution_and_genre_boxplot.png"
    fig.savefig(p3, dpi=200)
    plt.close(fig)
    generated_files.append(p3)

    # ------------------------------------------------------------------
    # Chart 4: User Rating Distribution
    # ------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(9, 5))
    rating_counts = df["User Rating"].value_counts().sort_index()
    ax.bar(rating_counts.index.astype(str), rating_counts.values, color="#805AD5", edgecolor="white")

    mean_rating = df["User Rating"].mean()
    median_rating = df["User Rating"].median()
    ax.set_title(
        f"Distribution of Amazon User Ratings (Mean = {mean_rating:.2f}, Median = {median_rating:.2f})",
        fontsize=13,
        fontweight="bold",
    )
    ax.set_xlabel("User Rating (out of 5.0)", fontsize=11)
    ax.set_ylabel("Number of Bestseller Entries", fontsize=11)

    for i, val in enumerate(rating_counts.values):
        ax.text(i, val + 2, str(val), ha="center", va="bottom", fontsize=9)

    ax.set_ylim(0, rating_counts.max() + 18)
    plt.tight_layout()

    p4 = charts_dir / "04_rating_distribution.png"
    fig.savefig(p4, dpi=200)
    plt.close(fig)
    generated_files.append(p4)

    # ------------------------------------------------------------------
    # Chart 5: User Rating vs Reviews Scatter Plot
    # ------------------------------------------------------------------
    r_pearson = eda_results["pearson_corr"].loc["User Rating", "Reviews"]
    r_spearman = eda_results["spearman_corr"].loc["User Rating", "Reviews"]

    fig, ax = plt.subplots(figsize=(10, 6))
    sns.scatterplot(
        data=df,
        x="User Rating",
        y="Reviews",
        hue="Genre",
        palette=GENRE_PALETTE,
        alpha=0.72,
        s=65,
        ax=ax,
    )
    ax.set_title(
        f"User Rating vs. Review Count by Genre\n(Pearson r = {r_pearson:.3f}, Spearman rho = {r_spearman:.3f})",
        fontsize=13,
        fontweight="bold",
    )
    ax.set_xlabel("User Rating (out of 5.0)", fontsize=11)
    ax.set_ylabel("Number of Amazon Reviews", fontsize=11)

    # Annotate the single highest-reviewed entry for clarity
    top_row = df.loc[df["Reviews"].idxmax()]
    ax.annotate(
        f"{top_row['Name']} ({top_row['Reviews']:,})",
        xy=(top_row["User Rating"], top_row["Reviews"]),
        xytext=(top_row["User Rating"] - 0.55, top_row["Reviews"] - 5000),
        arrowprops={"arrowstyle": "->", "color": "#4A5568"},
        fontsize=9,
        fontweight="bold",
    )

    plt.tight_layout()
    p5 = charts_dir / "05_rating_vs_reviews_scatter.png"
    fig.savefig(p5, dpi=200)
    plt.close(fig)
    generated_files.append(p5)

    # ------------------------------------------------------------------
    # Chart 6: Yearly Trends (2009–2019)
    # ------------------------------------------------------------------
    yearly = eda_results["yearly_summary"]
    fig, axes = plt.subplots(2, 1, figsize=(11, 8.5), sharex=True, gridspec_kw={"hspace": 0.28})

    # Top panel: Fiction vs Non Fiction count per year
    axes[0].plot(yearly["Year"], yearly["NonFiction_Count"], marker="o", linewidth=2.2,
                 color=GENRE_PALETTE["Non Fiction"], label="Non Fiction")
    axes[0].plot(yearly["Year"], yearly["Fiction_Count"], marker="s", linewidth=2.2,
                 color=GENRE_PALETTE["Fiction"], label="Fiction")
    axes[0].set_title("Annual Genre Mix and Average Rating / Price Trends (2009–2019)",
                      fontsize=13, fontweight="bold")
    axes[0].set_ylabel("Entries per Year (Total = 50)", fontsize=11)
    axes[0].set_ylim(10, 40)
    axes[0].legend(loc="upper right")

    # Bottom panel: Average User Rating & Average Price over years
    ax_rating = axes[1]
    ax_price = ax_rating.twinx()

    l1 = ax_rating.plot(yearly["Year"], yearly["Avg_Rating"], marker="o", linewidth=2.2,
                        color="#805AD5", label="Avg User Rating (left)")
    l2 = ax_price.plot(yearly["Year"], yearly["Avg_Price"], marker="^", linestyle="--", linewidth=2.2,
                       color="#38A169", label="Avg Price USD (right)")

    ax_rating.set_xlabel("Year", fontsize=11)
    ax_rating.set_ylabel("Average User Rating", fontsize=11, color="#805AD5")
    ax_price.set_ylabel("Average Price (USD)", fontsize=11, color="#38A169")
    ax_rating.set_xticks(yearly["Year"])

    lines = l1 + l2
    labels = [line.get_label() for line in lines]
    ax_rating.legend(lines, labels, loc="lower center", bbox_to_anchor=(0.5, 1.01), ncol=2, frameon=True)

    fig.subplots_adjust(top=0.93, bottom=0.08, left=0.08, right=0.92)
    p6 = charts_dir / "06_yearly_trends_2009_2019.png"
    fig.savefig(p6, dpi=200)
    plt.close(fig)
    generated_files.append(p6)

    # ------------------------------------------------------------------
    # Chart 7: Correlation Heatmap
    # ------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(7, 5.5))
    sns.heatmap(
        eda_results["pearson_corr"],
        annot=True,
        fmt=".3f",
        cmap="coolwarm",
        center=0,
        vmin=-1,
        vmax=1,
        square=True,
        linewidths=0.5,
        ax=ax,
    )
    ax.set_title("Pearson Correlation Heatmap (Numeric Features)", fontsize=13, fontweight="bold")
    plt.tight_layout()

    p7 = charts_dir / "07_correlation_heatmap.png"
    fig.savefig(p7, dpi=200)
    plt.close(fig)
    generated_files.append(p7)

    for chart_path in generated_files:
        print(f"  -> Saved chart: {chart_path}")

    return generated_files
