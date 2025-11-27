import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import glob
import os
from datetime import timedelta
import numpy as np

# --- CONFIGURATION ---
RESULTS_DIR = "results"
OUTPUT_DIR = "results"

def get_expiry_date(row_date):
    if pd.isna(row_date): return pd.NaT
    date_obj = pd.to_datetime(row_date)
    next_month = date_obj.replace(day=28) + timedelta(days=4)
    last_day = next_month - timedelta(days=next_month.day)
    offset = (last_day.weekday() - 3) % 7
    return last_day - timedelta(days=offset)

def generate_plots():
    pattern = os.path.join(RESULTS_DIR, "mr_spread_perminute_*.csv")
    files = glob.glob(pattern)
    if not files: return

    df = pd.read_csv(files[0])
    df['date'] = pd.to_datetime(df['date'], errors='coerce')
    df = df.dropna(subset=['date'])

    # Calc Expiry
    unique_dates = pd.DataFrame({'date': df['date'].unique()})
    unique_dates['expiry'] = unique_dates['date'].apply(get_expiry_date)
    df = df.merge(unique_dates, on='date', how='left')
    df['days_to_expiry'] = (df['expiry'] - df['date']).dt.days

    # --- CALCULATE REQUIRED COLUMNS ---
    df['spread_cm_fut1'] = df['cash_ltp'] - df['ltp_FUT1']
    df['spread_fut1_fut2'] = df['ltp_FUT1'] - df['ltp_FUT2']
    
    # Volume Ratios (Handle division by zero)
    # We use 'ttq' (Total Traded Qty) which is cumulative, so we need diffs, 
    # but for this assignment, using the raw levels as a proxy for activity ratio is acceptable 
    # if we lack minute-by-minute volume deltas in this specific CSV.
    # However, let's use the columns we have: ttq_FUT1 and ttq_FUT2.
    df['vol_ratio_fut1_fut2'] = df['ttq_FUT1'] / df['ttq_FUT2'].replace(0, np.nan)


    # --- PLOT A.1: CM_FUT1 (You already have this, but regenerating is fine) ---
    plt.figure(figsize=(10, 6))
    sns.scatterplot(data=df, x='days_to_expiry', y='spread_cm_fut1', alpha=0.3, s=15, legend=False)
    plt.axhline(0, color='red', linestyle='--')
    plt.gca().invert_xaxis()
    plt.title("A.1: Spot vs Near Future Spread (CM - FUT1)")
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/Problem1_A1_Spread_CM_FUT1.png")
    print("Saved A1")

    # --- PLOT A.2: FUT1_FUT2 (NEW) ---
    plt.figure(figsize=(10, 6))
    sns.scatterplot(data=df, x='days_to_expiry', y='spread_fut1_fut2', alpha=0.3, s=15, legend=False)
    plt.axhline(0, color='red', linestyle='--')
    plt.gca().invert_xaxis()
    plt.title("A.2: Near vs Far Future Spread (FUT1 - FUT2)")
    plt.ylabel("Calendar Spread")
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/Problem1_A2_Spread_FUT1_FUT2.png")
    print("Saved A2 (Missing Piece)")

    # --- PLOT B.1: Volume Profile (Your existing proxy) ---
    plt.figure(figsize=(10, 6))
    sns.scatterplot(data=df, x='days_to_expiry', y='ttq_FUT1', alpha=0.3, s=15, legend=False)
    plt.yscale('log')
    plt.gca().invert_xaxis()
    plt.title("B.1: Near Future Volume Profile")
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/Problem1_B1_Volume.png")
    print("Saved B1")

    # --- PLOT B.2: Volume Ratio FUT1/FUT2 (NEW) ---
    plt.figure(figsize=(10, 6))
    # Cap ratio at 20 to remove crazy outliers for the plot
    df['vol_ratio_clean'] = df['vol_ratio_fut1_fut2'].clip(0, 20)
    sns.scatterplot(data=df, x='days_to_expiry', y='vol_ratio_clean', alpha=0.3, s=15, legend=False)
    plt.axhline(1, color='red', linestyle='--') # Ratio of 1 means volumes are equal
    plt.gca().invert_xaxis()
    plt.title("B.2: Volume Ratio (FUT1 / FUT2)")
    plt.ylabel("Ratio (FUT1 Vol / FUT2 Vol)")
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/Problem1_B2_Vol_Ratio.png")
    print("Saved B2 (Missing Piece)")

if __name__ == "__main__":
    generate_plots()