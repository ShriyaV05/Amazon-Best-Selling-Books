# Final Data Analysis Report: Amazon Top 50 Bestselling Books (2009–2019)

---

## 1. Project Title and Overview

**Project Title:** Amazon Bestselling Books (2009–2019) – Exploratory Data Analysis (EDA)

This project performs a complete, reproducible Python data analytics study on Amazon's annual Top 50 bestselling books from **2009 through 2019** (`550` total entries across `11` years). Using Python, Pandas, NumPy, Matplotlib, and Seaborn, the pipeline loads the raw Kaggle CSV without modifying it, audits data quality, applies minimal justified text standardizations, conducts statistical and group-wise analysis, answers ten core analytical questions, and produces seven visualizations.

---

## 2. Problem Statement

Online book marketplaces publish bestseller lists shaped by pricing strategies, reader ratings, review volume, genre preferences, and repeat-hit titles. Looking at a raw 550-row table makes it hard to separate genuine long-term patterns from isolated outliers—for instance, whether Fiction or Non Fiction dominates Amazon's bestseller list, whether higher review counts correlate with higher star ratings, how book prices behave across genres and years, and which authors appear most consistently.

The goal is to turn this raw historical table into clean, verifiable, evidence-backed insights while avoiding common analytical traps (such as treating multi-year bestseller appearances as duplicates or mistaking Amazon review counts for total book sales).

---

## 3. Project Objectives

1. Inspect and verify the raw Kaggle dataset (`550` rows, `7` columns) while preserving the original CSV untouched.
2. Audit data quality thoroughly—checking missing values, exact duplicates, multi-edition/multi-year appearances, text encoding artifacts, inconsistent spellings, `$0` prices, and statistical outliers.
3. Perform minimal, well-justified data cleaning on a separate copy (`data/bestsellers_cleaned.csv`).
4. Conduct univariate, bivariate, statistical, and group-wise Exploratory Data Analysis (EDA).
5. Answer ten specific business and reader-behavior questions directly from observed data.
6. Communicate findings visually through seven publication-quality Matplotlib and Seaborn charts.
7. Document all findings, numerical results, limitations, and next steps clearly for technical review.

---

## 4. Dataset Source and Description

- **Dataset Name:** Amazon Top 50 Bestselling Books 2009–2019
- **Author / Curator:** Sooter Saalu (Kaggle)
- **Source URL:** https://www.kaggle.com/datasets/sootersaalu/amazon-top-50-bestselling-books-2009-2019
- **Original File:** `data/bestsellers with categories.csv` (`51,161` bytes; SHA-256: `e10c2bd55a63a073200b4d14de3e10a71c493f28006b6b48d499febabdcce7cc`)
- **Structure:** `550` rows × `7` columns, representing the Top 50 bestselling books for each of the `11` years from `2009` to `2019` (`50 × 11 = 550` entries). Genre labels were originally categorized using Goodreads data.

---

## 5. Explanation of All Seven Dataset Columns

| # | Column Name | Data Type | Meaning & Role in Analysis |
|---|-------------|-----------|--------------------------|
| 1 | `Name` | `str` (Text) | Title of the book as listed on Amazon. A single title can appear in multiple years (`96` titles appear more than once). |
| 2 | `Author` | `str` (Text) | Author (or organization, e.g., `American Psychological Association`, `Gallup`) credited for the book. |
| 3 | `User Rating` | `float64` | Amazon customer star rating out of `5.0` (observed range: `3.3` to `4.9`). |
| 4 | `Reviews` | `int64` | Number of customer reviews recorded for that book on Amazon at the time of data collection (observed range: `37` to `87,841`). |
| 5 | `Price` | `int64` | Listed price in US dollars (`$0` to `$105`), rounded to whole dollars. |
| 6 | `Year` | `int64` | The calendar year (`2009`–`2019`) in which the book ranked in Amazon's Top 50 bestseller list. |
| 7 | `Genre` | `str` (Categorical) | Binary category classifying each book as `Fiction` or `Non Fiction`. |

---

## 6. Tools and Technologies Used

- **Python (`3.14`):** Core programming language for modular data scripts.
- **Pandas (`3.1.2`):** CSV ingestion, DataFrame inspection, string cleaning, `groupby()` aggregations, and correlation analysis.
- **NumPy (`2.5.5`):** Array-backed numerical summaries (mean, median, percentiles, standard deviation, variance).
- **Matplotlib (`3.11.2`):** Figure/axes management, bar charts, dual-axis line plots, and chart export (`Agg` backend).
- **Seaborn (`0.13.2`):** Statistical visualizations (histograms with KDE, box plots, scatter plots, and annotated correlation heatmaps).

---

## 7. Methodology and Workflow

The pipeline is implemented sequentially in `src/` and orchestrated by `src/main.py`:

1. **Dataset Loading (`src/data_loader.py`):** Reads `data/bestsellers with categories.csv` in read-only fashion and records its SHA-256 digest before and after execution.
2. **Initial Inspection (`src/data_loader.py`):** Prints dimensions, column names, data types, missing counts, `head()`, `tail()`, and `describe()`.
3. **Data Quality Audit (`src/data_cleaning.py`):** Checks missing values, exact duplicates, same-year multiple editions, repeat titles, encoding characters, spelling/casing variants, `$0` prices, and IQR outliers.
4. **Targeted Data Cleaning (`src/data_cleaning.py`):** Creates a `.copy()`, cleans only verified text/encoding inconsistencies, and exports `data/bestsellers_cleaned.csv`.
5. **EDA, Statistical & Group-Wise Analysis (`src/eda_analysis.py`):** Computes central tendency, dispersion, skewness, Pearson & Spearman correlations, and answers all 10 analytical questions, saving summary CSVs under `outputs/summary_tables/`.
6. **Data Visualization (`src/visualizations.py`):** Generates 7 high-resolution PNG charts under `outputs/charts/`.
7. **Verification (`src/main.py`):** Confirms zero runtime errors, saves full console logs to `outputs/analysis_results.txt`, and verifies the original CSV SHA-256 hash remained identical.

---

## 8. Data Inspection Results

Running `inspect_dataset()` on the original CSV yielded:

- **Shape:** `550` rows × `7` columns
- **Missing Values:** `0` across every column (`Name`, `Author`, `User Rating`, `Reviews`, `Price`, `Year`, `Genre`)
- **Data Types:** `Name` (`str`), `Author` (`str`), `User Rating` (`float64`), `Reviews` (`int64`), `Price` (`int64`), `Year` (`int64`), `Genre` (`str`)
- **Year Coverage:** Exactly `50` entries for every year from `2009` to `2019` (`11` years)
- **Raw Uniqueness:** `351` unique `Name` values, `248` unique `Author` values, `2` unique `Genre` values (`Non Fiction` = `310`, `Fiction` = `240`)

---

## 9. Data Cleaning Performed and Reasons

### What Was Checked and Fixed
1. **Whitespace Trimming:** Stripped leading/trailing spaces on `Name`, `Author`, and `Genre`.
2. **Encoding Artifact Removal (`2` rows):** Author names `'Delegates of the Constitutional\x85'` and `'The Staff of The Late Show with\x85'` contained the Windows-1252 ellipsis control character `\x85`. Replaced `\x85` with `...`.
3. **Author Name Standardization (`2` cases):**
   - `'George R. R. Martin'` → `'George R.R. Martin'`
   - `'J. K. Rowling'` → `'J.K. Rowling'`
   - *Reason:* Without merging spacing variants, J.K. Rowling and George R.R. Martin are split across separate groups during author aggregations. This reduced unique authors from `248` to `246`.
4. **Book Title Capitalization Standardization (`1` case):**
   - `'The 5 Love Languages: The Secret to Love that Lasts'` → `'The 5 Love Languages: The Secret to Love That Lasts'`
   - *Reason:* Ensures all `10` appearances of Gary Chapman's book group together as one title, reducing unique titles from `351` to `350`.
5. **Explicit Data Types:** Verified `User Rating` as `float64` and `Reviews`, `Price`, `Year` as `int64`.

### What Was Intentionally Preserved (and Why)
- **Zero exact duplicate rows (`0`):** None existed across all 7 columns.
- **Multi-year appearances (`96` titles):** Books appearing in multiple years (e.g., *The 5 Love Languages* for 10 years, *APA Publication Manual 6th Ed.* for 10 years) represent valid annual Top 50 rankings, **not** duplicates.
- **Same-year dual listings (`6` rows / `3` books):** *The Fault in Our Stars* (`2014`, `$7` and `$13`), *The Help* (`2011`, `$7` and `$8`), and *Unbroken* (`2014`, `$13` and `$16`) appear twice in the same year at different prices—reflecting separate editions/formats on Amazon's Top 50 list. Deleting them would break the 50-books-per-year structure.
- **Zero-price entries (`12` rows):** Titles such as *To Kill a Mockingbird* (2013–2016), *Little Blue Truck* (2014), and *The Constitution of the United States* (2016) list `Price = $0`. These likely reflect free Kindle promotions or public-domain/scraping artifacts. They were kept in `bestsellers_cleaned.csv` and analyzed both alongside all books and separately (`Price > 0`).

---

## 10. Detailed EDA Findings (Answering All 10 Questions)

### Q1. Which authors appear most frequently in the bestseller dataset?
After standardizing author spellings, **Jeff Kinney** leads with **`12` appearances** (`12` unique books from the *Diary of a Wimpy Kid* series), followed by **Rick Riordan** (`11` appearances, `10` unique books), **Suzanne Collins** (`11` appearances, `5` unique books), and **Gary Chapman** (`11` appearances, `2` unique books).

| Rank | Author | Appearances | Unique Books | Avg Rating | Avg Price ($) |
|---:|---|---:|---:|---:|---:|
| 1 | Jeff Kinney | 12 | 12 | 4.800 | 9.25 |
| 2 | Rick Riordan | 11 | 10 | 4.773 | 9.91 |
| 3 | Suzanne Collins | 11 | 5 | 4.664 | 13.36 |
| 4 | Gary Chapman | 11 | 2 | 4.736 | 17.18 |
| 5 | American Psychological Association | 10 | 1 | 4.500 | 46.00 |
| 6 | Dr. Seuss | 9 | 2 | 4.878 | 8.67 |
| 7 | Gallup | 9 | 1 | 4.000 | 17.00 |
| 8 | J.K. Rowling | 8 | 8 | 4.550 | 23.88 |
| 9 | Rob Elliott | 8 | 2 | 4.562 | 4.00 |
| 10 | Stephenie Meyer | 7 | 7 | 4.657 | 19.86 |

*Interpretation:* Repeat author presence comes from two distinct patterns—**prolific series authors** releasing new hits almost every year (Jeff Kinney, Rick Riordan, J.K. Rowling) versus **evergreen reference/self-help titles** returning year after year (APA Manual, Gallup's *StrengthsFinder 2.0*, Gary Chapman).

### Q2. Which genre has more entries?
**Non Fiction** holds the majority with **`310` entries (`56.36%`)** across `190` unique titles (`159` unique authors), compared to **Fiction** with **`240` entries (`43.64%`)** across `160` unique titles (`89` unique authors).

### Q3. What is the average, median, and distribution of book prices?
- **All `550` entries:** Mean = **`$13.10`**, Median = **`$11.00`**, Mode = **`$8.00`**, Std Dev = **`$10.84`**, Range = **`$0`–`$105`**.
- **Paid books only (`n = 538`, excluding `$0`):** Mean = **`$13.39`**, Median = **`$11.00`**, Range = **`$1`–`$105`**.
- Because high-priced outliers pull the mean upward (skewness = `3.685`), the **median (`$11.00`)** better represents a typical bestseller price. Overall, **`85.45%`** (`470` of `550` entries) are priced between `$1` and `$20`:

| Price Tier | Count | Share (%) |
|---|---:|---:|
| `$0` (Free/Promo) | 12 | 2.18% |
| `$1 - $10` | 254 | 46.18% |
| `$11 - $20` | 216 | 39.27% |
| `$21 - $30` | 42 | 7.64% |
| Above `$30` | 26 | 4.73% |

### Q4. Which books have the highest user ratings?
The maximum `User Rating` in the dataset is **`4.9` out of `5.0`**, achieved by **`28` unique titles** (`52` total entries). The most persistent `4.9`-rated titles across multiple years are:
- *Oh, the Places You'll Go!* — Dr. Seuss (`8` appearances: 2012–2019, `$8.00`, `21,834` reviews)
- *The Very Hungry Caterpillar* — Eric Carle (`7` appearances: 2013–2019, `$5.00`, `19,546` reviews)
- *Jesus Calling: Enjoying Peace in His Presence* — Sarah Young (`6` appearances: 2011–2016, `$8.00`, `19,576` reviews)
- *The Wonderful Things You Will Be* — Emily Winfield Martin (`4` appearances: 2016–2019, `$10.00`, `8,842` reviews)

Children's classics, illustrated editions (e.g., *Harry Potter* Illustrated Editions, *Dog Man* series), and devotional/gift books dominate the `4.9` tier (`23` of `28` titles are Fiction, mostly children's/YA).

### Q5. Which books have the highest review counts?
Grouping by unique title (`max(Reviews)` to avoid double-counting multi-year appearances), **Fiction dominates the top 10 most-reviewed titles** (`9` of `10`):

| Rank | Book Title | Author | Genre | Reviews | Rating | Appearances |
|---:|---|---|---|---:|---:|---:|
| 1 | Where the Crawdads Sing | Delia Owens | Fiction | 87,841 | 4.8 | 1 (2019) |
| 2 | The Girl on the Train | Paula Hawkins | Fiction | 79,446 | 4.1 | 2 (2015–2016) |
| 3 | Becoming | Michelle Obama | Non Fiction | 61,133 | 4.8 | 2 (2018–2019) |
| 4 | Gone Girl | Gillian Flynn | Fiction | 57,271 | 4.0 | 3 (2012–2014) |
| 5 | The Fault in Our Stars | John Green | Fiction | 50,482 | 4.7 | 4 (2012–2014) |
| 6 | The Nightingale: A Novel | Kristin Hannah | Fiction | 49,288 | 4.8 | 2 (2015–2016) |
| 7 | Fifty Shades of Grey (Book 1) | E L James | Fiction | 47,265 | 3.8 | 2 (2012–2013) |
| 8 | The Martian | Andy Weir | Fiction | 39,459 | 4.7 | 1 (2015) |
| 9 | All the Light We Cannot See | Anthony Doerr | Fiction | 36,348 | 4.6 | 2 (2014–2015) |
| 10 | The Alchemist | Paulo Coelho | Fiction | 35,799 | 4.7 | 1 (2014) |

*Important Caveat:* High review counts indicate strong reader engagement/controversy or recency on Amazon—**not** unit sales volume.

### Q6. Is there a relationship between ratings and reviews?
- **Pearson linear correlation (`r`):** **`-0.0017`** (virtually zero linear relationship)
- **Spearman rank correlation (`rho`):** **`0.2005`** (weak positive monotonic relationship)
- *Why do Pearson and Spearman differ?* Several polarizing mega-hit novels—such as *Fifty Shades of Grey* (`3.8` stars, `47,265` reviews), *Gone Girl* (`4.0` stars, `57,271` reviews), and *The Girl on the Train* (`4.1` stars, `79,446` reviews)—received massive review volume alongside relatively lower star ratings, pulling the linear Pearson correlation down to zero even though typical higher-rated entries (`4.7`–`4.9`) tend to have slightly higher median reviews (`9,722`–`10,966.5`) than mid-rated entries (`4.2`–`4.4`, median `1,941.5`–`6,740`).

### Q7. How do prices differ between Fiction and Non Fiction?
Non Fiction bestsellers are notably more expensive than Fiction bestsellers:

| Genre | Entries | Mean Price | Median Price | Std Dev | Min | Q1 | Q3 | Max |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Fiction | 240 | $10.85 | $9.00 | $8.57 | $0 | $6.00 | $13.00 | $82 |
| Non Fiction | 310 | $14.84 | $12.00 | $12.04 | $0 | $8.00 | $17.00 | $105 |

On average, Non Fiction costs **`$3.99` more** (`$14.84` vs. `$10.85`) and has a `$3.00` higher median (`$12.00` vs. `$9.00`), driven partly by academic manuals, study guides, and hardcover reference books. Meanwhile, Fiction has higher average reviews (`15,683.79` vs. `9,065.15`) and a slightly higher average rating (`4.65` vs. `4.60`).

### Q8. Which authors have the highest average ratings?
`14` authors hold a perfect **`4.900`** average rating across all appearances, though `7` of them appeared only once. Filtering to authors with **at least `3` bestseller appearances** highlights consistent excellence:

| Rank | Author | Appearances | Unique Books | Avg Rating | Max Reviews |
|---:|---|---:|---:|---:|---:|
| 1 | Eric Carle | 7 | 1 | 4.900 | 19,546 |
| 2 | Dav Pilkey | 7 | 6 | 4.900 | 12,619 |
| 3 | Sarah Young | 6 | 1 | 4.900 | 19,576 |
| 4 | Emily Winfield Martin | 4 | 1 | 4.900 | 8,842 |
| 5 | Dr. Seuss | 9 | 2 | 4.878 | 21,834 |
| 6 | Brandon Stanton | 3 | 2 | 4.833 | 3,490 |
| 7 | Jeff Kinney | 12 | 12 | 4.800 | 9,413 |
| 8 | Laura Hillenbrand | 5 | 1 | 4.800 | 29,673 |
| 9 | R. J. Palacio | 5 | 1 | 4.800 | 21,625 |
| 10 | Giles Andreae | 5 | 1 | 4.800 | 14,038 |

### Q9. How do bestseller entries and ratings vary across years?
Every year contains exactly `50` entries. Non Fiction led in `10` of the `11` years; **2014** was the sole year where Fiction outnumbered Non Fiction (`29` Fiction vs. `21` Non Fiction). Average ratings rose steadily from **`4.532` (2012)** to **`4.740` (2019)**, while average prices declined from **`$15.40` (2009)** to **`$10.08` (2019)** and average review counts grew from **`4,710.1` (2009)** to **`15,898.3` (2019)**:

| Year | Fiction | Non Fiction | Avg Rating | Median Rating | Avg Price ($) | Median Price ($) | Avg Reviews |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 2009 | 24 | 26 | 4.584 | 4.60 | 15.40 | 12.0 | 4,710.1 |
| 2010 | 20 | 30 | 4.558 | 4.60 | 13.48 | 12.5 | 5,479.6 |
| 2011 | 21 | 29 | 4.558 | 4.60 | 15.10 | 13.0 | 8,100.8 |
| 2012 | 21 | 29 | 4.532 | 4.60 | 15.30 | 13.0 | 13,090.9 |
| 2013 | 24 | 26 | 4.554 | 4.60 | 14.60 | 12.5 | 13,098.1 |
| 2014 | 29 | 21 | 4.622 | 4.65 | 14.64 | 10.0 | 15,859.9 |
| 2015 | 17 | 33 | 4.648 | 4.70 | 10.42 | 9.0 | 14,233.4 |
| 2016 | 19 | 31 | 4.678 | 4.70 | 13.18 | 9.0 | 14,196.0 |
| 2017 | 24 | 26 | 4.660 | 4.70 | 11.38 | 9.0 | 12,888.4 |
| 2018 | 21 | 29 | 4.668 | 4.70 | 10.52 | 8.0 | 13,930.4 |
| 2019 | 20 | 30 | 4.740 | 4.80 | 10.08 | 10.0 | 15,898.3 |

### Q10. Are there any unusual values or outliers?
1. **High-Price Outliers (`31` IQR outliers above `$29.50`):** Headlined by *Diagnostic and Statistical Manual of Mental Disorders, 5th Edition: DSM-5* (`$105` in 2013 & 2014), *The Twilight Saga Collection* (`$82` in 2009), *Hamilton: The Revolution* (`$54` in 2016), *The Book of Basketball* (`$53` in 2009), *Harry Potter Paperback Box Set* (`$52` in 2016), and `10` appearances of the *APA Publication Manual 6th Ed.* (`$46`).
2. **Zero-Price Records (`12` entries):** e.g., *To Kill a Mockingbird* (`2013–2016`), *Diary of a Wimpy Kid* titles (`2011, 2013, 2017`), *Frozen* (`2014`), *Little Blue Truck* (`2014`).
3. **Low-Rating Outliers (`21` IQR outliers below `4.05`):** The lowest-rated entries are *The Casual Vacancy* by J.K. Rowling (`3.3`, 2012), *Go Set a Watchman* by Harper Lee (`3.6`, 2015), *Fifty Shades of Grey* (`3.8`, 2012–2013), *Allegiant* (`3.9`, 2013), and *The Goldfinch* (`3.9`, 2013–2014).
4. **High-Review Outliers (`17` IQR outliers above `37,046.12`):** Led by *Where the Crawdads Sing* (`87,841`), *The Girl on the Train* (`79,446`), and *Becoming* (`61,133`).

---

## 11. Statistical Analysis

| Feature | Count | Mean | Median | Mode | Std Dev | Variance | Skewness | Min | Q1 (25%) | Q3 (75%) | IQR | Max |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `User Rating` | 550 | 4.618 | 4.7 | 4.8 | 0.227 | 0.052 | -1.502 | 3.3 | 4.5 | 4.80 | 0.30 | 4.9 |
| `Reviews` | 550 | 11,953.282 | 8,580.0 | 8,580.0 | 11,731.132 | 1.376e+08 | 2.422 | 37.0 | 4,058.0 | 17,253.25 | 13,195.25 | 87,841.0 |
| `Price` ($) | 550 | 13.100 | 11.0 | 8.0 | 10.842 | 117.555 | 3.685 | 0.0 | 7.0 | 16.00 | 9.00 | 105.0 |

- **Skewness Insights:**
  - `User Rating` (`-1.502`) is strongly **left-skewed**: bestsellers cluster tightly between `4.5` and `4.9`, with only a small tail extending down to `3.3`.
  - `Reviews` (`+2.422`) and `Price` (`+3.685`) are strongly **right-skewed**, meaning a handful of mega-viral books and expensive box sets/manuals inflate the mean well above the median.
- **Correlation Highlights (Pearson `r` / Spearman `rho`):**
  - `Reviews` vs. `Year`: `r = 0.2636`, `rho = 0.3938` (later-year entries have more accumulated reviews).
  - `User Rating` vs. `Year`: `r = 0.2424`, `rho = 0.2869` (average ratings trended upward over the decade).
  - `User Rating` vs. `Price`: `r = -0.1331`, `rho = -0.2311` (weak negative correlation—higher-priced manuals/collections tend to get slightly lower ratings than inexpensive children's/popular titles).

---

## 12. All Important Charts with Explanations

1. **[01_genre_distribution.png](../outputs/charts/01_genre_distribution.png)** — Grouped bar chart comparing `Total Bestseller Entries` and `Unique Book Titles` across `Fiction` and `Non Fiction`. Shows Non Fiction leads both in total appearances (`310`, `56.4%`) and unique titles (`190` vs `160`).
2. **[02_top_10_authors.png](../outputs/charts/02_top_10_authors.png)** — Horizontal bar chart ranking the Top 10 most frequent authors by appearances while annotating unique books per author, clearly distinguishing prolific series writers (Jeff Kinney: `12` entries / `12` unique) from single-title repeat winners (APA: `10` entries / `1` unique).
3. **[03_price_distribution_and_genre_boxplot.png](../outputs/charts/03_price_distribution_and_genre_boxplot.png)** — Histogram with KDE plus Genre Box Plot. Shows the right-skewed price distribution (`Mean = $13.10`, `Median = $11.00`) and confirms Non Fiction's higher median price (`$12` vs `$9`) and `$105` outlier (`DSM-5`).
4. **[04_rating_distribution.png](../outputs/charts/04_rating_distribution.png)** — Bar chart of `User Rating` frequencies (`3.3` to `4.9`), illustrating strong left-skewness with `4.8` as the modal peak (`127` entries) and `4.6`–`4.9` accounting for `392` of `550` entries (`71.27%`).
5. **[05_rating_vs_reviews_scatter.png](../outputs/charts/05_rating_vs_reviews_scatter.png)** — Scatter plot of `User Rating` vs. `Reviews` colored by `Genre`, visually confirming why Pearson `r = -0.002` (viral, polarizing Fiction books around `3.8`–`4.1` accumulate tens of thousands of reviews just like `4.8`-rated hits like *Where the Crawdads Sing* at `87,841`).
6. **[06_yearly_trends_2009_2019.png](../outputs/charts/06_yearly_trends_2009_2019.png)** — Two-panel time-series chart across `2009–2019`. Top panel shows Non Fiction dominating every year except `2014`; bottom panel reveals rising average ratings (`4.58` → `4.74`) alongside declining average prices (`$15.40` → `$10.08`).
7. **[07_correlation_heatmap.png](../outputs/charts/07_correlation_heatmap.png)** — Annotated Pearson correlation matrix heatmap showing weak-to-moderate correlations with `Year` (`+0.242` with Rating, `+0.264` with Reviews, `-0.154` with Price) and near-zero linear correlation (`-0.002`) between `User Rating` and `Reviews`.

---

## 13. Key Insights

1. **Non Fiction Dominates, Fiction Sparks Engagement:** Non Fiction claims `56.36%` of all bestseller slots (`310/550`), yet Fiction titles earn **`73%` higher average reviews** (`15,683.8` vs. `9,065.2`) and slightly higher ratings (`4.65` vs. `4.60`).
2. **Affordable Pricing Is the Sweet Spot:** Over `85%` of all bestselling entries cost `$20` or less (`median = $11.00`, `mode = $8.00`), and average list price dropped by roughly a third from `$15.40` (`2009`) to `$10.08` (`2019`).
3. **Two Paths to Bestseller Longevity:** Authors dominate either via **multi-book series** (Jeff Kinney `12/12`, Rick Riordan `11/10`, J.K. Rowling `8/8`) or **perennial reference/self-help guides** (*The 5 Love Languages* `10` years, *APA Manual* `10` years, *StrengthsFinder 2.0* `9` years).
4. **Popularity Does Not Guarantee High Ratings:** Polarizing titles like *Fifty Shades of Grey* (`3.8` stars, `47,265` reviews) and *The Girl on the Train* (`4.1` stars, `79,446` reviews) prove that massive readership/review volume does not imply universal praise (`Pearson r = -0.0017`).
5. **Children's & Gift Books Hold Top Ratings:** Nearly all multi-year `4.9`-rated titles are children's classics or illustrated editions (*Oh, the Places You'll Go!*, *The Very Hungry Caterpillar*, *The Wonderful Things You Will Be*, *Dog Man*).

---

## 14. Conclusion

Analysis of all `550` entries from Amazon's 2009–2019 Top 50 Bestsellers shows that sustained commercial success on Amazon favors **accessible pricing (`$8–$15`)**, **strong reader satisfaction (`median 4.7` stars)**, and either **deep multi-book series loyalty** or **long-lived Non Fiction utility**. Over the 11-year window, average bestseller ratings climbed while average prices fell and review counts expanded substantially.

---

## 15. Limitations of the Dataset

1. **No Sales Units or Revenue:** Ranking in the Top 50 does not disclose copies sold or rank position (`#1` vs `#50`), and `Reviews` cannot be treated as a direct proxy for unit sales.
2. **Static Snapshot of Cumulative Reviews & Prices:** Repeat books (e.g., *You Are a Badass* 2016–2019 showing identical `14,331` reviews across all 4 years) carry a single scraped snapshot of Amazon reviews/prices rather than historical values recorded in each specific year.
3. **Coarse Genre Classification:** Only two broad labels (`Fiction`, `Non Fiction`) exist; subgenres (children's, thriller, self-help, textbooks) must be inferred manually from titles.
4. **Format & Promotion Mixing:** Hardcover, paperback, box sets (`$52`–`$82`), academic manuals (`$105`), and `$0` promotional listings are mixed into a single `Price` column.
5. **Time Span Ends at 2019:** Post-2019 market shifts (pandemic reading boom, BookTok/social-media-driven trends) are outside this dataset.

---

## 16. Possible Future Improvements

1. **Subgenre Tagging:** Enrich books with granular subgenres (e.g., Children's, Self-Help, Thriller, Academic/Reference) via external APIs (Open Library / Google Books) to compare sub-markets fairly.
2. **Format Normalization:** Separate single books from box sets (`Harry Potter Box Set`, `Twilight Saga Collection`) and `$0` promotional entries when modeling price trends.
3. **Extend Time Coverage:** Combine with post-2019 annual Amazon bestseller lists (`2020–2025`) to examine whether rising ratings and falling prices continued.
4. **NLP on Book Titles:** Analyze title keywords and subtitle patterns (e.g., *"A Novel"*, *"Guide"*, *"Workbook"*) between Fiction and Non Fiction bestsellers.
