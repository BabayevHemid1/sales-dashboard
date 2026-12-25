# Sales Analytics Dashboard

Interactive retail sales dashboard built with Python, Pandas, Plotly, and Streamlit.

## Business question
Which regions, categories, and sales channels drive revenue and profit after discounts?

## Dataset
- Synthetic retail orders for portfolio use
- 3,500 orders across 2024-2025
- Regions: Baku, Ganja, Sumqayit, Shaki
- Fields include revenue, cost, profit, discount, segment, and sales channel

This is demonstration data, not a real company extract.

## What I did
1. Generated a reproducible sales dataset
2. Cleaned dates and calculated profit margin
3. Built KPI cards for revenue, profit, orders, AOV, and margin
4. Added filters for date, region, category, segment, and channel
5. Summarized category, region, product, and channel performance

## Key insights from the sample data
- Electronics is the main revenue driver, with about 2.15M of 4.09M total revenue.
- Overall profit margin is about 19.9%.
- Office Supplies has a smaller revenue base, so growth here will not move total profit as much as Electronics or Furniture.
- Channel performance is relatively close; Retail leads both revenue and profit in this sample.

## Stack
- Python
- Pandas
- Plotly
- Streamlit
- Jupyter Notebook

## Project structure
```text
sales-dashboard/
├── app.py
├── requirements.txt
├── data/sales_data.csv
├── notebooks/sales_analysis.ipynb
└── src/
    ├── generate_data.py
    └── prepare_metrics.py
```

## How to run
```bash
pip install -r requirements.txt
python src/generate_data.py
streamlit run app.py
```

The sample CSV is already included, so `generate_data.py` is only needed if you want to recreate it.

## Author
Hamid Babayev  
Full Stack Developer & Data Analyst  
GitHub: [BabayevHemid1](https://github.com/BabayevHemid1)  
Portfolio: [hemidbabayev.ai.studio](https://hemidbabayev.ai.studio/)
