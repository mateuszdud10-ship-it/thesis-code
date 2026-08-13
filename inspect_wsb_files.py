"""
Inspect the 6 WallStreetBets raw CSV files.
Run from your project root with: python inspect_wsb_files.py
(make sure conda env 'thesis' is activated first)
"""

import pandas as pd
import os

DATA_DIR = "data/raw/reddit"
years = [2019, 2020, 2021, 2022, 2023, 2024]

for year in years:
    fname = f"wallstreetbets_{year}.csv"
    fpath = os.path.join(DATA_DIR, fname)

    if not os.path.exists(fpath):
        print(f"\n=== {fname} ===")
        print("FILE NOT FOUND at expected path:", fpath)
        continue

    df = pd.read_csv(fpath)

    print(f"\n=== {fname} ===")
    print("Rows:", len(df))
    print("Columns:", list(df.columns))

    # Try to find a timestamp/date column automatically
    date_col = None
    for candidate in ["created_utc", "timestamp", "date", "created", "time"]:
        if candidate in df.columns:
            date_col = candidate
            break

    if date_col is not None:
        # Handle unix timestamps (int/float) vs already-parsed dates
        if pd.api.types.is_numeric_dtype(df[date_col]):
            parsed = pd.to_datetime(df[date_col], unit="s", errors="coerce")
        else:
            parsed = pd.to_datetime(df[date_col], errors="coerce")
        print(f"Date column used: '{date_col}'")
        print("Min date:", parsed.min())
        print("Max date:", parsed.max())
        print("Rows with unparseable dates:", parsed.isna().sum())
    else:
        print("No obvious date column found. Columns are:", list(df.columns))

    # Show a sample row so we can eyeball text/score/comments fields
    print("Sample row:")
    print(df.iloc[0].to_dict() if len(df) > 0 else "EMPTY FILE")

print("\n\nDone. Please copy/paste this full output back into the chat.")
