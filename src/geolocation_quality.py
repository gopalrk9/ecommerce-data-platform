
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data" / "raw"
OUTPUT_DIR = PROJECT_ROOT / "data" / "processed"


def main():

    file_path = DATA_DIR / "olist_geolocation_dataset.csv"

    df = pd.read_csv(file_path)

    # Remove exact duplicates for analysis
    clean_df = df.drop_duplicates().copy()

    clean_output = OUTPUT_DIR / "geolocation_deduplicated.csv"

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    clean_df.to_csv(clean_output, index=False)

    print(f"Cleaned dataset saved to: {clean_output}")

    clean_output = OUTPUT_DIR / "geolocation_deduplicated.csv"

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    clean_df.to_csv(clean_output, index=False)

    print(f"Cleaned dataset saved to: {clean_output}")

    # Count actual unique latitude-longitude pairs
    coordinate_counts = (
        clean_df.groupby("geolocation_zip_code_prefix")
        [["geolocation_lat", "geolocation_lng"]]
        .apply(lambda group: len(group.drop_duplicates()))
    )

    # Identify ZIP prefixes associated with multiple states
    state_counts = (
        clean_df.groupby("geolocation_zip_code_prefix")
        ["geolocation_state"]
        .nunique()
    )

    conflicts = state_counts[state_counts > 1].index

    conflict_report = clean_df[
        clean_df["geolocation_zip_code_prefix"].isin(conflicts)
    ].copy()

    print("\n--- GEOGRAPHIC DATA QUALITY REPORT ---")

    print(f"Original records: {len(df):,}")
    print(f"Records after deduplication: {len(clean_df):,}")
    print(f"Exact duplicates removed: {len(df) - len(clean_df):,}")

    print(f"\nUnique ZIP prefixes: {clean_df['geolocation_zip_code_prefix'].nunique():,}")

    print(f"ZIP prefixes with multiple states: {len(conflicts)}")

    print("\nActual unique coordinate pairs:")
    print(clean_df[["geolocation_lat", "geolocation_lng"]]
          .drop_duplicates().shape[0])

    print("\nConflicting ZIP prefixes:")
    print(sorted(conflicts.tolist()))

    # Save conflict report
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    output_file = OUTPUT_DIR / "geolocation_state_conflicts.csv"

    conflict_report.to_csv(output_file, index=False)

    print(f"\nConflict report saved to: {output_file}")


if __name__ == "__main__":
    main()
