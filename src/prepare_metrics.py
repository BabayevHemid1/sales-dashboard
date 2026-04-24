import pandas as pd


df = pd.read_csv('/mnt/data/sales_dashboard_project/data/sales_data.csv', parse_dates=['order_date'])
df['month'] = df['order_date'].dt.to_period('M').astype(str)

summary = pd.DataFrame({
    'metric': ['total_revenue', 'total_profit', 'total_orders', 'avg_order_value'],
    'value': [
        df['revenue'].sum(),
        df['profit'].sum(),
        df['order_id'].nunique(),
        df.groupby('order_id')['revenue'].sum().mean(),
    ]
})
summary.to_csv('/mnt/data/sales_dashboard_project/outputs/summary_metrics.csv', index=False)
print(summary)
