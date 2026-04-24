# Sales Analytics Dashboard

A complete portfolio-ready **Sales Analytics Dashboard** project for data analytics job applications.

## Project Overview
This project analyzes retail sales performance using Python and Streamlit. It includes:
- Clean sales dataset
- Interactive dashboard
- Exploratory analysis notebook
- Reproducible project structure
- Clear README for recruiters and hiring managers

## Business Questions Answered
- Which categories generate the most revenue?
- Which regions are the most profitable?
- What are the monthly sales and profit trends?
- Which products drive the highest revenue?
- Which customer segments and channels perform best?

## Project Structure
```bash
sales_dashboard_project/
├── app.py
├── requirements.txt
├── README.md
├── data/
│   └── sales_data.csv
├── notebooks/
│   └── sales_analysis.ipynb
├── outputs/
│   └── summary_metrics.csv
└── src/
    ├── generate_data.py
    └── prepare_metrics.py
```

## Dataset
The project uses a realistic synthetic retail sales dataset with **3,500 orders** across:
- 4 regions
- 4 product categories
- multiple customer segments
- multiple sales channels
- two years of data (2024-2025)

Main columns:
- order_id
- order_date
- region
- category
- product_name
- quantity
- unit_price
- discount
- revenue
- cost
- profit

## Tools Used
- **Python**
- **Pandas**
- **Plotly**
- **Streamlit**
- **Jupyter Notebook**

## How to Run
### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Start the dashboard
```bash
streamlit run app.py
```

### 3. Open in browser
Streamlit will give you a local URL, usually:
```bash
http://localhost:8501
```

## Suggested GitHub Description
> Interactive sales analytics dashboard built with Python, Pandas, Plotly, and Streamlit. Includes KPI tracking, regional and category performance analysis, and monthly revenue/profit trends.

## Key Insights Example
- Electronics and Furniture are strong revenue drivers.
- Baku tends to lead total sales volume.
- Revenue and profit rise in Q4 due to seasonal demand.
- Online and B2B channels contribute significantly to total sales.

## How to Present This in Interviews
Say that you:
1. defined business questions,
2. cleaned and analyzed the data,
3. built KPI views,
4. created interactive filters,
5. translated findings into business insights.

## Next Improvements
- Add forecasting
- Add customer retention metrics
- Deploy to Streamlit Community Cloud
- Connect to a real SQL database or API
