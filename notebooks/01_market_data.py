import yfinance as yf
import pandas as pd
import numpy as np

# ── 1. DOWNLOAD RAW DATA ─────────────────────────────────────────
print("Downloading VIX and SPY from Yahoo Finance...")

raw_vix = yf.download("^VIX", start="2019-01-01", end="2024-12-31")
raw_spy = yf.download("SPY",  start="2019-01-01", end="2024-12-31")

# ── 2. KEEP ONLY WHAT WE NEED ────────────────────────────────────
vix = raw_vix[["Close"]].rename(columns={"Close": "VIX"})
spy = raw_spy[["Close", "Volume"]].rename(
    columns={"Close": "SPY_close", "Volume": "SPY_volume"}
)

# ── 3. MERGE ON SHARED TRADING DAYS ──────────────────────────────
df = vix.join(spy, how="inner")

# ── 4. COMPUTE DERIVED VARIABLES ─────────────────────────────────

# Returns
df["SPY_return"]     = df["SPY_close"].pct_change()
df["SPY_log_return"] = np.log(df["SPY_close"] / df["SPY_close"].shift(1))

# Realized volatility (5-day rolling, annualised) → robustness DV
df["realized_vol_5d"] = df["SPY_log_return"].rolling(5).std() * np.sqrt(252)

# Lagged VIX → regression controls
df["VIX_lag1"] = df["VIX"].shift(1)
df["VIX_lag2"] = df["VIX"].shift(2)

# Forward VIX → your main dependent variable (what you want to predict)
df["VIX_t1"] = df["VIX"].shift(-1)

# Day of week (0=Monday, 4=Friday) → day-effect control
df["day_of_week"] = df.index.dayofweek

# ── 5. DROP ROWS WITH MISSING VALUES ─────────────────────────────
df.dropna(inplace=True)
df.index.name = "date"

# ── 6. SAVE ──────────────────────────────────────────────────────
df.to_csv("data/processed/market_data.csv")

# ── 7. QUICK SANITY CHECK ────────────────────────────────────────
print(f"\n✅ Saved {len(df)} trading days → data/processed/market_data.csv")
print(f"   Date range: {df.index[0].date()} → {df.index[-1].date()}")
print(f"   Columns: {list(df.columns)}")
print("\nLast 5 rows:")
print(df[["VIX", "SPY_return", "realized_vol_5d", "VIX_t1"]].tail(5).round(4))

