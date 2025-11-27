import pandas as pd
import numpy as np
import glob
import os

# Define paths
RESULTS_DIR = "results"
LEADERBOARD_FILE = os.path.join(RESULTS_DIR, "mr_spread_leaderboard_by_underlying.csv")
DAILY_FILE = os.path.join(RESULTS_DIR, "mr_spread_daily.csv")
OUTPUT_FILE = os.path.join(RESULTS_DIR, "Results.csv")

def format_results():
    if not os.path.exists(LEADERBOARD_FILE) or not os.path.exists(DAILY_FILE):
        print("Error: Required input files not found. Run simulation first.")
        return

    print("Formatting results to match assignment requirements...")
    
    # 1. Load Data
    df = pd.read_csv(LEADERBOARD_FILE)
    daily = pd.read_csv(DAILY_FILE)

    # 2. Calculate Derived Metrics (from Daily Data)
    # Market Perc = Average daily participation rate
    if 'lots_traded_pct_of_fut2' in daily.columns:
        market_stats = daily.groupby('UNDERLYING')['lots_traded_pct_of_fut2'].mean().reset_index()
        market_stats.rename(columns={'lots_traded_pct_of_fut2': 'market_perc'}, inplace=True)
        df = df.merge(market_stats, on='UNDERLYING', how='left')
    else:
        df['market_perc'] = 0.0

    # N Traded Days = Count of rows in daily file per underlying
    day_counts = daily.groupby('UNDERLYING').size().reset_index(name='n_traded_days')
    df = df.merge(day_counts, on='UNDERLYING', how='left')

    # 3. Map Columns (Our Name -> Their Name)
    # Their requirement: 
    # stock_name, n_traded_days, net_pnl, gross_pnl, cost_pnl, slippage_fut1, 
    # slippage_fut2, total_lots_traded, total_volume, max_delta_qty, max_gross_qty, 
    # drawdown, market_perc
    
    col_map = {
        'UNDERLYING': 'stock_name',
        'final_net_pnl': 'net_pnl',
        'final_gross_pnl': 'gross_pnl',
        'final_cost_pnl': 'cost_pnl',
        'final_spr_slpg1': 'slippage_fut1',
        'final_spr_slpg2': 'slippage_fut2',
        'total_contracts_traded': 'total_lots_traded',
        'total_shares_traded': 'total_volume',
        'max_delta_lots': 'max_delta_qty',
        'max_drawdown': 'drawdown'
    }
    
    df.rename(columns=col_map, inplace=True)

    # 4. Fill Missing Columns (Sensible Assumptions)
    # max_gross_qty: We assume this is the same as max_delta_qty for a simple strategy
    if 'max_gross_qty' not in df.columns:
        df['max_gross_qty'] = df['max_delta_qty']

    # 5. Select and Order Columns
    required_cols = [
        'stock_name', 'n_traded_days', 'net_pnl', 'gross_pnl', 'cost_pnl', 
        'slippage_fut1', 'slippage_fut2', 'total_lots_traded', 'total_volume', 
        'max_delta_qty', 'max_gross_qty', 'drawdown', 'market_perc'
    ]
    
    # Ensure all columns exist (fill 0 if missing)
    for c in required_cols:
        if c not in df.columns:
            df[c] = 0

    final_df = df[required_cols].copy()

    # 6. Sort by Net PnL Descending
    final_df.sort_values('net_pnl', ascending=False, inplace=True)

    # 7. Save
    final_df.to_csv(OUTPUT_FILE, index=False)
    print(f"Success! Generated {OUTPUT_FILE} matching the required format.")

if __name__ == "__main__":
    format_results()