import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title='Sales Analytics Dashboard', page_icon='📊', layout='wide')

@st.cache_data

def load_data():
    df = pd.read_csv('data/sales_data.csv', parse_dates=['order_date', 'ship_date'])
    df['month'] = df['order_date'].dt.to_period('M').astype(str)
    df['year'] = df['order_date'].dt.year
    df['profit_margin'] = (df['profit'] / df['revenue']).fillna(0)
    return df


def format_currency(v):
    return f'${v:,.0f}'


df = load_data()

st.title('📊 Sales Analytics Dashboard')
st.caption('Interactive portfolio project for data analytics roles.')

with st.sidebar:
    st.header('Filters')
    min_date = df['order_date'].min().date()
    max_date = df['order_date'].max().date()
    date_range = st.date_input('Order date range', value=(min_date, max_date), min_value=min_date, max_value=max_date)

    selected_regions = st.multiselect('Region', sorted(df['region'].unique()), default=sorted(df['region'].unique()))
    selected_categories = st.multiselect('Category', sorted(df['category'].unique()), default=sorted(df['category'].unique()))
    selected_segments = st.multiselect('Segment', sorted(df['segment'].unique()), default=sorted(df['segment'].unique()))
    selected_channels = st.multiselect('Sales Channel', sorted(df['sales_channel'].unique()), default=sorted(df['sales_channel'].unique()))

filtered = df.copy()
if isinstance(date_range, tuple) and len(date_range) == 2:
    start_date, end_date = pd.to_datetime(date_range[0]), pd.to_datetime(date_range[1])
    filtered = filtered[(filtered['order_date'] >= start_date) & (filtered['order_date'] <= end_date)]
filtered = filtered[
    filtered['region'].isin(selected_regions)
    & filtered['category'].isin(selected_categories)
    & filtered['segment'].isin(selected_segments)
    & filtered['sales_channel'].isin(selected_channels)
]

if filtered.empty:
    st.warning('No data matches the selected filters.')
    st.stop()

total_revenue = filtered['revenue'].sum()
total_profit = filtered['profit'].sum()
total_orders = filtered['order_id'].nunique()
avg_order_value = filtered.groupby('order_id')['revenue'].sum().mean()
profit_margin = total_profit / total_revenue if total_revenue else 0

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric('Revenue', format_currency(total_revenue))
c2.metric('Profit', format_currency(total_profit))
c3.metric('Orders', f'{total_orders:,}')
c4.metric('Avg Order Value', format_currency(avg_order_value))
c5.metric('Profit Margin', f'{profit_margin:.1%}')

monthly = filtered.groupby('month', as_index=False)[['revenue', 'profit']].sum().sort_values('month')
category_perf = filtered.groupby('category', as_index=False)[['revenue', 'profit']].sum().sort_values('revenue', ascending=False)
region_perf = filtered.groupby('region', as_index=False)[['revenue', 'profit']].sum().sort_values('revenue', ascending=False)
product_perf = filtered.groupby('product_name', as_index=False)[['revenue', 'profit', 'quantity']].sum().sort_values('revenue', ascending=False).head(10)
segment_perf = filtered.groupby('segment', as_index=False)[['revenue', 'profit']].sum().sort_values('revenue', ascending=False)
channel_perf = filtered.groupby('sales_channel', as_index=False)[['revenue', 'profit']].sum().sort_values('revenue', ascending=False)

fig_monthly = px.line(monthly, x='month', y=['revenue', 'profit'], markers=True, title='Monthly Revenue and Profit')
fig_category = px.bar(category_perf, x='category', y='revenue', color='profit', title='Revenue by Category')
fig_region = px.bar(region_perf, x='region', y='revenue', color='profit', title='Revenue by Region')
fig_product = px.bar(product_perf, x='product_name', y='revenue', color='quantity', title='Top 10 Products by Revenue')
fig_segment = px.pie(segment_perf, values='revenue', names='segment', title='Revenue Share by Segment')
fig_channel = px.bar(channel_perf, x='sales_channel', y='profit', title='Profit by Sales Channel')

r1c1, r1c2 = st.columns(2)
r1c1.plotly_chart(fig_monthly, use_container_width=True)
r1c2.plotly_chart(fig_category, use_container_width=True)

r2c1, r2c2 = st.columns(2)
r2c1.plotly_chart(fig_region, use_container_width=True)
r2c2.plotly_chart(fig_product, use_container_width=True)

r3c1, r3c2 = st.columns(2)
r3c1.plotly_chart(fig_segment, use_container_width=True)
r3c2.plotly_chart(fig_channel, use_container_width=True)

st.subheader('Detailed data')
st.dataframe(filtered.sort_values('order_date', ascending=False), use_container_width=True)

st.subheader('Key insights')
insights = []
if not category_perf.empty:
    top_cat = category_perf.iloc[0]
    insights.append(f"Top category: **{top_cat['category']}** with {format_currency(top_cat['revenue'])} revenue.")
if not region_perf.empty:
    top_region = region_perf.iloc[0]
    insights.append(f"Best region: **{top_region['region']}** with {format_currency(top_region['revenue'])} revenue.")
if not product_perf.empty:
    top_product = product_perf.iloc[0]
    insights.append(f"Top product: **{top_product['product_name']}** sold {int(top_product['quantity'])} units and generated {format_currency(top_product['revenue'])}.")
insights.append(f"Overall profit margin is **{profit_margin:.1%}**.")
for item in insights:
    st.markdown(f'- {item}')
