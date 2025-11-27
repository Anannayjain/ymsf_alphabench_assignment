import pandas as pd
import numpy as np
import os
from datetime import timedelta, datetime

def get_expiry_date(date_obj):
    """
    Calculates the last Thursday of the month for a given date object.
    """
    # Start with the last day of the current month
    # Logic: Go to 28th, add 4 days (get into next month), subtract day number to get last day of current
    next_month = date_obj.replace(day=28) + timedelta(days=4)
    last_day_of_month = next_month - timedelta(days=next_month.day)
    
    # Find the last Thursday
    # weekday(): Mon=0 ... Thu=3 ... Sun=6
    offset = (last_day_of_month.weekday() - 3) % 7
    expiry_date = last_day_of_month - timedelta(days=offset)
    
    return pd.Timestamp(expiry_date)

def load_and_process_data(filepath):
    print(f"Loading {filepath}...")
    
    # 1. Extract Date from Filename (e.g., '.../20250217.data.csv' -> '20250217')
    filename = os.path.basename(filepath)
    date_str = filename.split('.')[0]  # Get the part before the first dot
    
    try:
        file_date = datetime.strptime(date_str, "%Y%m%d").date()
    except ValueError:
        # Fallback if filename isn't a date, use today or raise error
        print(f"Warning: Could not parse date from filename '{filename}'. Using dummy date.")
        file_date = datetime.now().date()

    # 2. Load CSV
    df = pd.read_csv(filepath)
    
    # 3. Create a proper Datetime Column
    # We combine the file_date with the 'time' column string
    # Format appears to be HH:MM:SS.000000000
    df['datetime'] = pd.to_datetime(str(file_date) + ' ' + df['time'])
    
    # 4. Calculate Expiry (Last Thursday)
    # Since all rows in one file usually belong to the same month, calculate once
    current_expiry = get_expiry_date(file_date)
    
    # 5. Calculate Days to Expiry
    df['days_to_expiry'] = (current_expiry - df['datetime']).dt.days
    
    return df

if __name__ == "__main__":
    # Update this path to your actual file
    # Ensure you point to one of the CSVs inside the extracted folder
    test_path = "data/customdata_new/customdata_new/trading.end_time__15-30-00/20250217.data.csv"
    
    if os.path.exists(test_path):
        df = load_and_process_data(test_path)
        print("Data loaded successfully!")
        print(df[['datetime', 'name', 'ltp', 'days_to_expiry']].head())
    else:
        print(f"File not found: {test_path}")
        print("Please update 'test_path' in the script to point to a valid CSV file.")