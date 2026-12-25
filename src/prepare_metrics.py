from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_PATH = BASE_DIR / "data" / "sales_data.csv"
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_PATH = OUTPUT_DIR / "summary_metrics.csv"

df = pd.read_csv(DATA_PATH, parse_dates=["order_date"])
df["month"] = df["order_date"].dt.to_period("M").astype(str)

summary = pd.DataFrame(
    {
        "metric": ["total_revenue", "total_profit", "total_orders", "avg_order_value"],
        "value": [
            df["revenue"].sum(),
            df["profit"].sum(),
            df["order_id"].nunique(),
            df.groupby("order_id")["revenue"].sum().mean(),
        ],
    }
)

OUTPUT_DIR.mkdir(exist_ok=True)
summary.to_csv(OUTPUT_PATH, index=False)
print(summary)
print("Saved to", OUTPUT_PATH)
