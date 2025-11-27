import pandas as pd
import numpy as np
import os
import glob

# Paths
RESULTS_DIR = "results"
# We specifically look for the E1.5_TP0.5_SL2.0 files you confirmed you have
PERF_FILE = os.path.join(RESULTS_DIR, "mr_spread_perminute_E1.5_TP0.5_SL2.0.csv")
TRADES_FILE = os.path.join(RESULTS_DIR, "mr_spread_trades_E1.5_TP0.5_SL2.0.csv")
OUTPUT_FILE = os.path.join(RESULTS_DIR, "mr_spread_daily.csv")

def generate_daily():
    if not os.path.exists(PERF_FILE) or not os.path.exists(TRADES_FILE):
        print("Error: Could not find per-minute or trades CSVs.")
        print(f"Looking for: {PERF_FILE}")
        return

    print("Generating missing daily data...")
    perf = pd.read_csv(PERF_FILE)
    tlog = pd.read_csv(TRADES_FILE)

    # Ensure dates
    perf['date'] = pd.to_datetime(perf['date'])
    tlog['date'] = pd.to_datetime(tlog['date'])

    # --- LOGIC COPIED FROM run_sim.py TO RECONSTRUCT DAILY STATS ---
    
    # 1. Lots traded today
    lots_day = (
        tlog.groupby(['UNDERLYING','date'], as_index=False)
            .agg(lots_traded=('delta_lots', lambda x: int(np.abs(x).sum())))
    )

    # 2. FUT2 EOD contracts (Market Volume Proxy)
    # We take the max of ttq_FUT2 for that day/underlying
    fut2_eod = (
        perf.groupby(['UNDERLYING','date'], as_index=False)
            .agg(fut2_total_contracts=('ttq_FUT2', 'max'))
    )

    # 3. Merge
    daily = lots_day.merge(fut2_eod, on=['UNDERLYING','date'], how='outer')
    daily['lots_traded'] = daily['lots_traded'].fillna(0).astype(int)
    
    # 4. Calculate Market Percentage
    daily['lots_traded_pct_of_fut2'] = np.where(
        (daily['fut2_total_contracts'] > 0) & (~daily['fut2_total_contracts'].isna()),
        100.0 * daily['lots_traded'] / daily['fut2_total_contracts'],
        0.0
    )

    # Save
    daily.to_csv(OUTPUT_FILE, index=False)
    print(f"Success! Created {OUTPUT_FILE}")

if __name__ == "__main__":
    generate_daily()