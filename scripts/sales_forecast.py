
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# File paths
DATA_FILE = BASE_DIR / "data" / "monthly_sales.csv"
REPORT_DIR = BASE_DIR / "reports"
REPORT_FILE = REPORT_DIR / "sales_forecast.csv"
CHART_FILE = REPORT_DIR / "sales_forecast_chart.png"

# Create reports folder
REPORT_DIR.mkdir(exist_ok=True)

# Load monthly sales data
df = pd.read_csv(DATA_FILE)

# Convert month column to datetime
df["month"] = pd.to_datetime(df["month"])

# Sort data by month
df = df.sort_values("month").reset_index(drop=True)

# Create numeric time index
df["month_number"] = np.arange(len(df))

# Fit a linear trend to historical sales
slope, intercept = np.polyfit(
    df["month_number"],
    df["total_sales"],
    1
)

# Forecast the next 3 months
future_month_numbers = np.arange(
    len(df),
    len(df) + 3
)

forecast_values = slope * future_month_numbers + intercept

# Create future dates
last_month = df["month"].max()

future_months = pd.date_range(
    start=last_month + pd.offsets.MonthBegin(1),
    periods=3,
    freq="MS"
)

# Create forecast table
forecast_df = pd.DataFrame({
    "month": future_months,
    "forecast_sales": np.round(forecast_values, 0)
})

# Save forecast report
forecast_df.to_csv(REPORT_FILE, index=False)

# Create sales forecast chart
plt.figure(figsize=(10, 5))

plt.plot(
    df["month"],
    df["total_sales"],
    marker="o",
    label="Historical Sales"
)

plt.plot(
    forecast_df["month"],
    forecast_df["forecast_sales"],
    marker="o",
    linestyle="--",
    label="Forecast Sales"
)

plt.title("Monthly Sales Forecast")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.legend()
plt.grid(True)
plt.tight_layout()

# Save chart
plt.savefig(CHART_FILE)
plt.close()

print("Sales forecast generated successfully!")
print(f"Forecast report: {REPORT_FILE}")
print(f"Forecast chart: {CHART_FILE}")
print()
print(forecast_df)
