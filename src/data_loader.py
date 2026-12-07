"""
data_loader.py
--------------
Step 1 & Step 2 of the Data Analytics workflow:
- Define project paths cleanly using pathlib
- Load the original Amazon Bestselling Books CSV dataset
- Perform initial structural inspection (shape, columns, data types, missing values, preview)
"""

from pathlib import Path
import pandas as pd


# Define the project root directory (parent of the 'src' folder)
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Define standard project folders and file paths
DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_PATH = DATA_DIR / "bestsellers with categories.csv"
CLEAN_DATA_PATH = DATA_DIR / "bestsellers_cleaned.csv"

OUTPUTS_DIR = PROJECT_ROOT / "outputs"
CHARTS_DIR = OUTPUTS_DIR / "charts"
TABLES_DIR = OUTPUTS_DIR / "summary_tables"
REPORTS_DIR = PROJECT_ROOT / "reports"


def load_dataset(filepath: Path = RAW_DATA_PATH) -> pd.DataFrame:
    """
    Load a CSV dataset into a Pandas DataFrame.

    Parameters
    ----------
    filepath : Path
        Path to the CSV file. Defaults to the original Kaggle CSV.

    Returns
    -------
    pd.DataFrame
        Loaded dataset.
    """
    if not filepath.exists():
        raise FileNotFoundError(
            f"Dataset file not found at: {filepath}\n"
            "Please place 'bestsellers with categories.csv' inside the 'data/' folder."
        )

    df = pd.read_csv(filepath, encoding="utf-8")
    return df


def inspect_dataset(df: pd.DataFrame) -> dict:
    """
    Inspect the loaded DataFrame and return a dictionary of key structural facts.

    Parameters
    ----------
    df : pd.DataFrame
        The DataFrame to inspect.

    Returns
    -------
    dict
        Summary metadata including shape, column names, dtypes, and missing counts.
    """
    rows, cols = df.shape
    missing_counts = df.isnull().sum()
    dtypes_dict = df.dtypes.astype(str).to_dict()

    print("=" * 70)
    print("STEP 2: INITIAL DATA INSPECTION")
    print("=" * 70)
    print(f"Dataset Shape      : {rows} rows x {cols} columns")
    print(f"Column Names       : {list(df.columns)}")
    print("\nData Types:")
    for col, dtype in dtypes_dict.items():
        print(f"  - {col:<15}: {dtype}")

    print("\nMissing Values per Column:")
    for col, count in missing_counts.items():
        print(f"  - {col:<15}: {count}")

    print("\nFirst 5 Rows (df.head()):")
    print(df.head().to_string(index=False))

    print("\nLast 5 Rows (df.tail()):")
    print(df.tail().to_string(index=False))

    print("\nBasic Statistical Summary (Numeric Columns):")
    print(df.describe().round(2).to_string())

    print("\nBasic Summary (Categorical / Text Columns):")
    print(df.describe(include="object").to_string())

    return {
        "rows": rows,
        "columns": cols,
        "column_names": list(df.columns),
        "dtypes": dtypes_dict,
        "missing_values": missing_counts.to_dict(),
    }
