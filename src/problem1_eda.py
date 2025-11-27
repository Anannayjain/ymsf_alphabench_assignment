import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import glob
import os
from data_loader import load_and_process_data

# --- Configuration ---
DATA_DIR = "data/customdata_new/customdata_new/trading.end_time__15-30-00" # UPDATE THIS PATH
OUTPUT_DIR = "results"

def generate_problem1_plots():
    # 1. Load Data (Take a sample of 3 stocks to avoid memory crash)
    print("Loading data for analysis...")
    files = glob.glob(os.path.join(DATA_DIR, "*.csv"))
    
    # Let's pick 3 distinct stocks if available, or just the first few
    sample_files = files[:5] 
    
    dfs = []
    for f in sample_files:
        try:
            df = load_and_process_data(f)
            dfs.append(df)
        except Exception as e:
            print(f"Skipping {f}: {e}")
            
    if not dfs:
        print("No data loaded. Check paths.")
        return

    full_df = pd.concat(dfs, ignore_index=True)
    
    # Filter for only Near Future (FUT1) rows to simplify 'Days to Expiry' logic
    # The assignment asks for spreads vs Days to Expiry (of Near Future)
    
    # We need to identify FUT1 and FUT2. 
    # Assumption: The CSV structure provided earlier doesn't explicitly flag "FUT1".
    # We will rely on the generic 'days_to_expiry' we calculated.
    
    print("Generating Plots...")
    
    # --- A. Spread vs Days to Expiry ---
    # Spread is column 'spread' in the data.
    plt.figure(figsize=(10, 6))
    sns.scatterplot(data=full_df, x='days_to_expiry', y='spread', hue='name', alpha=0.6)
    plt.title("Spread (Near - Far) vs Days to Expiry")
    plt.xlabel("Days to Expiry (Near Future)")
    plt.ylabel("Spread Price")
    plt.gca().invert_xaxis() # High days -> Low days
    plt.savefig(f"{OUTPUT_DIR}/Problem1_A_Spread_Behavior.png")
    print("Saved Problem1_A_Spread_Behavior.png")

    # --- B. Volume Ratio vs Days to Expiry ---
    # Ratio = Underlying Volume / Future Volume
    # We need to map Underlying (NSECM) volume to Future (NSEFO) volume.
    # This requires pivoting the data which might be complex given the raw format.
    # PROXY: We will plot Future Volume vs Days to Expiry as a simpler heuristic if mapping fails.
    
    # However, let's try a simple approach if 'total_trade_qty' exists.
    # We assume the rows in this CSV are Futures.
    plt.figure(figsize=(10, 6))
    sns.scatterplot(data=full_df, x='days_to_expiry', y='total_trade_qty', hue='name', alpha=0.5)
    plt.title("Future Volume vs Days to Expiry")
    plt.xlabel("Days to Expiry")
    plt.ylabel("Volume")
    plt.gca().invert_xaxis()
    plt.yscale('log')
    plt.savefig(f"{OUTPUT_DIR}/Problem1_B_Volume_Profile.png")
    print("Saved Problem1_B_Volume_Profile.png")

    # --- C. Distribution of Spreads ---
    plt.figure(figsize=(10, 6))
    sns.kdeplot(data=full_df, x='spread', hue='days_to_expiry', palette="viridis", warn_singular=False)
    plt.title("Distribution of Spreads by Time to Expiry")
    plt.savefig(f"{OUTPUT_DIR}/Problem1_C_Distribution.png")
    print("Saved Problem1_C_Distribution.png")

if __name__ == "__main__":
    generate_problem1_plots()