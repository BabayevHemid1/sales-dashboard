import os
import random
from datetime import datetime, timedelta
import pandas as pd

random.seed(42)

start_date = datetime(2024, 1, 1)
end_date = datetime(2025, 12, 31)
days = (end_date - start_date).days + 1

regions = {
    'Baku': ['Nizami', 'Yasamal', 'Narimanov', 'Khatai'],
    'Ganja': ['Kapaz', 'Nizami Ganja'],
    'Sumqayit': ['1-ci mikrorayon', '2-ci mikrorayon'],
    'Shaki': ['Central', 'North'],
}

categories = {
    'Electronics': [
        ('Laptop', 1200), ('Smartphone', 900), ('Headphones', 120), ('Tablet', 500), ('Smart Watch', 250)
    ],
    'Furniture': [
        ('Desk', 350), ('Chair', 180), ('Bookshelf', 240), ('Sofa', 950), ('Lamp', 70)
    ],
    'Office Supplies': [
        ('Notebook', 8), ('Printer Paper', 15), ('Pen Set', 12), ('Stapler', 9), ('Marker Pack', 11)
    ],
    'Home Appliances': [
        ('Microwave', 220), ('Vacuum Cleaner', 320), ('Blender', 85), ('Air Fryer', 180), ('Iron', 55)
    ],
}

segments = ['Consumer', 'Corporate', 'Small Business']
ship_modes = ['Standard', 'Express', 'Same Day']
payment_methods = ['Card', 'Cash', 'Bank Transfer']
channels = ['Online', 'Retail', 'B2B']

rows = []
order_count = 3500

for i in range(1, order_count + 1):
    order_date = start_date + timedelta(days=random.randint(0, days - 1))
    ship_delay = random.choice([1, 2, 3, 4, 5, 6])
    ship_date = order_date + timedelta(days=ship_delay)

    region = random.choice(list(regions.keys()))
    city = region
    district = random.choice(regions[region])

    category = random.choice(list(categories.keys()))
    product_name, base_price = random.choice(categories[category])

    quantity = random.randint(1, 8)
    unit_price = round(base_price * random.uniform(0.9, 1.15), 2)
    discount = random.choice([0, 0, 0.05, 0.1, 0.15, 0.2])
    revenue = round(unit_price * quantity * (1 - discount), 2)

    category_margin = {
        'Electronics': 0.18,
        'Furniture': 0.22,
        'Office Supplies': 0.35,
        'Home Appliances': 0.2,
    }[category]

    seasonal_factor = 1.0
    if order_date.month in [11, 12]:
        seasonal_factor += 0.08
    if order_date.month in [1, 2] and category == 'Electronics':
        seasonal_factor -= 0.03

    cost = round(revenue * (1 - (category_margin * seasonal_factor)) * random.uniform(0.97, 1.03), 2)
    profit = round(revenue - cost, 2)

    customer_id = f'CUST-{random.randint(1000, 1600)}'
    order_id = f'ORD-{10000 + i}'

    rows.append({
        'order_id': order_id,
        'order_date': order_date.strftime('%Y-%m-%d'),
        'ship_date': ship_date.strftime('%Y-%m-%d'),
        'region': region,
        'city': city,
        'district': district,
        'customer_id': customer_id,
        'segment': random.choice(segments),
        'sales_channel': random.choice(channels),
        'payment_method': random.choice(payment_methods),
        'ship_mode': random.choice(ship_modes),
        'category': category,
        'product_name': product_name,
        'quantity': quantity,
        'unit_price': unit_price,
        'discount': discount,
        'revenue': revenue,
        'cost': cost,
        'profit': profit,
    })


df = pd.DataFrame(rows)
output_dir = os.path.join(os.path.dirname(__file__), '..', 'data')
os.makedirs(output_dir, exist_ok=True)
output_path = os.path.join(output_dir, 'sales_data.csv')
df.to_csv(output_path, index=False)
print(df.head())
print('Rows:', len(df))
print('Saved to', os.path.abspath(output_path))
