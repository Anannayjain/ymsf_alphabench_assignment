#!/bin/bash

# 1. Activate Virtual Environment
if [ -d "venv" ]; then
    source venv/bin/activate || source venv/Scripts/activate
else
    echo "Virtual environment not found. Please run setup first."
    exit 1
fi

# 2. Define Directories
# DATA_DIR="data/customdata_new/customdata_new/trading.end_time__15-30-00"
DATA_DIR="C:\Users\Anannay\IITB\ymsf_assignment\data\customdata_new\customdata_new\trading.end_time__15-30-00"
RESULTS_DIR="results"

# 3. Create Results Directory if it doesn't exist
mkdir -p "$RESULTS_DIR"

echo "============================================"
echo "Starting AlphaBench Simulation..."
echo "Data Source: $DATA_DIR"
echo "Output Dir:  $RESULTS_DIR"
echo "============================================"

# 4. Run the Mean Reversion Simulation
# We use moderate parameters: Entry Z=1.5, TakeProfit=0.5, StopLoss=2.0
python src/run_sim.py \
    --entry 1.5 \
    --tp_off 0.5 \
    --stop_off 2.0 \
    --data_folder "$DATA_DIR" \
    --result_folder "$RESULTS_DIR" \
    --ncores 4 \
    --prefix "mr_spread"

echo "--------------------------------------------"
echo "Simulation Complete. Generating Leaderboards..."
echo "--------------------------------------------"

# 5. Combine Results (if you ran a grid, but here we run single for speed)
python src/combine_results.py \
    --result_folder "$RESULTS_DIR" \
    --prefix "mr_spread"

echo "============================================"
echo "Done! Results saved to $RESULTS_DIR"
echo "============================================"