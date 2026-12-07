"""
main.py
-------
End-to-end runner for the Amazon Bestselling Books (2009-2019) Data Analytics project.

Executes the full workflow in order:
1. Dataset loading (preserving the original CSV unchanged)
2. Initial data inspection
3. Data quality analysis
4. Minimal, justified data cleaning -> saves data/bestsellers_cleaned.csv
5. Exploratory, statistical, and group-wise analysis -> saves outputs/summary_tables/
6. Data visualization -> saves outputs/charts/
7. Writes full console output to outputs/analysis_results.txt
"""

from contextlib import redirect_stdout
import hashlib
import io

from data_loader import (
    RAW_DATA_PATH,
    CLEAN_DATA_PATH,
    OUTPUTS_DIR,
    CHARTS_DIR,
    TABLES_DIR,
    load_dataset,
    inspect_dataset,
)
from data_cleaning import analyze_data_quality, clean_dataset
from eda_analysis import run_eda_and_questions
from visualizations import create_all_visualizations


def file_sha256(filepath) -> str:
    """Return the SHA-256 hex digest of a file to verify it stays unchanged."""
    return hashlib.sha256(filepath.read_bytes()).hexdigest()


def main() -> None:
    """Run the complete analysis pipeline and save all outputs."""
    OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)
    raw_hash_before = file_sha256(RAW_DATA_PATH)

    buffer = io.StringIO()

    class TeeStream:
        """Write output simultaneously to console and an in-memory buffer."""

        def __init__(self, *streams):
            self.streams = streams

        def write(self, data):
            for stream in self.streams:
                stream.write(data)

        def flush(self):
            for stream in self.streams:
                stream.flush()

    import sys
    tee = TeeStream(sys.stdout, buffer)

    with redirect_stdout(tee):
        print("=" * 70)
        print("AMAZON TOP 50 BESTSELLING BOOKS (2009-2019) - DATA ANALYTICS")
        print("=" * 70)
        print(f"Original Dataset : {RAW_DATA_PATH}")
        print(f"SHA-256 (Before) : {raw_hash_before}")

        # 1 & 2. Load and inspect original dataset
        raw_df = load_dataset(RAW_DATA_PATH)
        inspect_dataset(raw_df)

        # 3 & 4. Audit quality and create cleaned copy
        analyze_data_quality(raw_df)
        clean_df = clean_dataset(raw_df, output_path=CLEAN_DATA_PATH)

        # 5, 6 & 7. Run EDA, statistics, group-wise analysis, and 10 questions
        eda_results = run_eda_and_questions(clean_df, tables_dir=TABLES_DIR)

        # 8. Generate charts
        create_all_visualizations(clean_df, eda_results, charts_dir=CHARTS_DIR)

        # Verify original CSV remained untouched
        raw_hash_after = file_sha256(RAW_DATA_PATH)
        print("\n" + "=" * 70)
        print("VERIFICATION")
        print("=" * 70)
        print(f"SHA-256 (After)  : {raw_hash_after}")
        print(f"Original CSV Unchanged: {raw_hash_before == raw_hash_after}")

    results_log_path = OUTPUTS_DIR / "analysis_results.txt"
    results_log_path.write_text(buffer.getvalue(), encoding="utf-8")
    print(f"\nFull analysis log saved to: {results_log_path}")


if __name__ == "__main__":
    main()
