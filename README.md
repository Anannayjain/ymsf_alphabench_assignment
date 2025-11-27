# Quantitative Research Assignment: StatArb on Calendar Spreads

**Author:** Anananay Jain  
**Institute:** IIT Bombay  
**Submission:** YMSF / AlphaBench QR Assignment

---

## 📌 Project Overview
This repository contains an end-to-end Quantitative Research pipeline developed for the **AlphaBench / YMSF Problem Statement**. The project implements a **Statistical Arbitrage (StatArb)** strategy focusing on **Calendar Spreads** in the Indian Derivatives Market (NSE).

The solution is divided into two core components:
1.  **Exploratory Data Analysis (EDA):** Validating the mean-reverting hypothesis of Spot-Future and Future-Future spreads.
2.  **Backtesting Engine:** A vectorized, high-frequency simulation of a Z-Score based Mean Reversion strategy.

---

## 📂 Repository Structure

```text
.
├── src/
│   ├── run_sim.py             # Core trading engine (Vectorized Pandas)
│   ├── combine_results.py     # Aggregates results from multiple runs
│   ├── data_loader.py         # Utility to parse timestamps and expiry dates
│   ├── problem1_plots_final.py# Generates analysis plots for Problem 1
│   ├── format_submission.py   # Formats final CSV to strict assignment specs
│   └── fix_daily_data.py      # Helper to reconstruct daily metrics
├── results/                   # (Generated) CSV reports and PNG plots
├── data/                      # (Ignored) Raw market data
├── run.sh                     # Orchestrator script for the entire pipeline
├── requirements.txt           # Python dependencies
└── README.md                  # Project documentation

