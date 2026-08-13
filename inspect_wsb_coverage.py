"""
Quick check on sampling coverage across the 6 WSB files.
Run from project root: python inspect_wsb_coverage.py
"""

import pandas as pd
import os

DATA_DIR = "data/raw/reddit"
years = [2019, 2020, 2021, 2022, 2023, 2024]

for year in years:
    fpath = os.path.join(DATA_DIR, f"wallstreetbets_{year}.csv")
    df = pd.read_csv(fpath, parse_dates=["date"])

    days_total = df["date"].nunique()
    low_cov_share = df["low_coverage"].mean() if "low_coverage" in df.columns else None
    avg_posts_per_day = df.groupby("date").size().mean()
    avg_reported_volume = df["post_volume"].mean() if "post_volume" in df.columns else None

    print(f"\n=== {year} ===")
    print("Unique days with data:", days_total)
    print("Avg rows (posts) collected per day:", round(avg_posts_per_day, 1))
    print("Avg reported post_volume per day:", round(avg_reported_volume, 1) if avg_reported_volume else "N/A")
    print("Share of rows flagged low_coverage:", round(low_cov_share, 3) if low_cov_share is not None else "N/A")
