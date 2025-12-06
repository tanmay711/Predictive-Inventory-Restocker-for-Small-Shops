import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# Product list - 30 diverse products for small shops
products = [
    'Shampoo', 'Soap', 'Toothpaste', 'Toothbrush', 'Conditioner',
    'Body Lotion', 'Face Cream', 'Deodorant', 'Razor', 'Shaving Cream',
    'Hand Sanitizer', 'Tissue Paper', 'Toilet Paper', 'Paper Towels',
    'Dish Soap', 'Laundry Detergent', 'Fabric Softener', 'Bleach',
    'Sponges', 'Trash Bags', 'Batteries', 'Light Bulbs', 'Matches',
    'Candles', 'Air Freshener', 'Cleaning Wipes', 'Glass Cleaner',
    'Floor Cleaner', 'Broom', 'Mop'
]

# Generate sales data for 30 products with larger, smoother numbers
start_date = datetime(2025, 8, 1)
end_date = datetime(2025, 9, 28)
date_range = pd.date_range(start=start_date, end=end_date, freq='D')

# Increased base sales rates (multiplied by 8-10x for smoother, larger numbers)
base_sales = {
    'Shampoo': 120, 'Soap': 200, 'Toothpaste': 96, 'Toothbrush': 64,
    'Conditioner': 80, 'Body Lotion': 56, 'Face Cream': 40, 'Deodorant': 144,
    'Razor': 48, 'Shaving Cream': 72, 'Hand Sanitizer': 160, 'Tissue Paper': 240,
    'Toilet Paper': 320, 'Paper Towels': 120, 'Dish Soap': 176, 'Laundry Detergent': 96,
    'Fabric Softener': 64, 'Bleach': 80, 'Sponges': 120, 'Trash Bags': 144,
    'Batteries': 80, 'Light Bulbs': 40, 'Matches': 64, 'Candles': 48,
    'Air Freshener': 96, 'Cleaning Wipes': 200, 'Glass Cleaner': 112,
    'Floor Cleaner': 88, 'Broom': 24, 'Mop': 24
}

sales_data = []

for product in products:
    base = base_sales.get(product, 80)
    
    # Initialize with a starting value around the base
    current_value = base * random.uniform(0.95, 1.05)
    
    # Use exponential smoothing for smoother transitions
    alpha = 0.4  # Smoothing factor (lower = smoother)
    
    for i, date in enumerate(date_range):
        # Add weekly seasonality (higher sales on weekends)
        day_of_week = date.weekday()
        if day_of_week >= 5:  # Weekend
            weekend_multiplier = random.uniform(1.10, 1.20)  # Weekend boost
        else:
            weekend_multiplier = random.uniform(0.95, 1.05)  # Weekday variation
        
        # Add small random variation around base (not cumulative trend)
        random_factor = random.uniform(0.92, 1.08)
        
        # Calculate target value (fluctuates around base, no steady trend)
        target_value = base * weekend_multiplier * random_factor
        
        # Apply exponential smoothing for smooth transitions
        current_value = alpha * target_value + (1 - alpha) * current_value
        
        # Ensure minimum value
        units_sold = max(1, int(current_value))
        
        sales_data.append({
            'Date': date,
            'Product': product,
            'Units_Sold': units_sold
        })

sales_df = pd.DataFrame(sales_data)

# Apply light smoothing using rolling average (2-day window for natural variation)
# This creates smoother transitions but keeps realistic fluctuations
for product in products:
    product_mask = sales_df['Product'] == product
    product_indices = sales_df[product_mask].index
    if len(product_indices) > 0:
        # Apply a 2-day rolling average for smoother transitions
        sales_df.loc[product_mask, 'Units_Sold'] = (
            sales_df.loc[product_mask, 'Units_Sold']
            .rolling(window=2, center=True, min_periods=1)
            .mean()
            .round()
            .astype(int)
        )

# Save to temporary file first, then replace
import os
import shutil
try:
    sales_df.to_excel('sales_data_temp.xlsx', index=False)
    if os.path.exists('sales_data.xlsx'):
        os.remove('sales_data.xlsx')
    shutil.move('sales_data_temp.xlsx', 'sales_data.xlsx')
    print(f"Generated sales data: {len(sales_df)} rows for {len(products)} products")
    print(f"Average daily sales per product: {sales_df.groupby('Product')['Units_Sold'].mean().mean():.1f} units")
except PermissionError:
    print("ERROR: Please close sales_data.xlsx if it's open in Excel or another program.")
    print("Saving to sales_data_new.xlsx instead...")
    sales_df.to_excel('sales_data_new.xlsx', index=False)
    print(f"Generated sales data: {len(sales_df)} rows for {len(products)} products")
    print(f"Average daily sales per product: {sales_df.groupby('Product')['Units_Sold'].mean().mean():.1f} units")

# Generate inventory data for 30 products
inventory_data = []

# Select some products to have low stock (for demonstration)
products_with_low_stock = random.sample(products, 8)  # 8 out of 30 will have low stock

for product in products:
    # Get average daily sales for this product
    product_sales = sales_df[sales_df['Product'] == product]
    avg_daily_sales = product_sales['Units_Sold'].mean()
    
    # Calculate appropriate stock levels (scaled up proportionally)
    # Min threshold: enough for 1 week
    min_threshold = int(avg_daily_sales * 7)
    
    # Safety buffer: 10-20% of weekly sales
    safety_buffer = int(avg_daily_sales * 7 * random.uniform(0.1, 0.2))
    
    # Current stock: varies based on whether product should have low stock
    if product in products_with_low_stock:
        # Low stock: 30-60% of minimum threshold
        current_stock = int(min_threshold * random.uniform(0.3, 0.6))
    else:
        # Normal stock: enough for 2-4 weeks
        current_stock = int(avg_daily_sales * random.uniform(14, 28))
    
    # Last updated: random date in the past month
    last_updated = datetime.now() - timedelta(days=random.randint(1, 30))
    
    inventory_data.append({
        'Product': product,
        'Current_Stock': current_stock,
        'Min_Threshold': min_threshold,
        'Last_Updated': last_updated,
        'Safety_Buffer': safety_buffer
    })

print(f"\nProducts with low stock (will need restocking): {', '.join(products_with_low_stock)}")

inventory_df = pd.DataFrame(inventory_data)
try:
    inventory_df.to_excel('inventory_temp.xlsx', index=False)
    if os.path.exists('inventory.xlsx'):
        os.remove('inventory.xlsx')
    shutil.move('inventory_temp.xlsx', 'inventory.xlsx')
    print(f"\nGenerated inventory data for {len(products)} products")
except PermissionError:
    print("ERROR: Please close inventory.xlsx if it's open in Excel or another program.")
    print("Saving to inventory_new.xlsx instead...")
    inventory_df.to_excel('inventory_new.xlsx', index=False)
    print(f"\nGenerated inventory data for {len(products)} products")
print("\nSample inventory data:")
print(inventory_df.head(10))
print("\nSample sales data (first product):")
sample_product = products[0]
sample_sales = sales_df[sales_df['Product'] == sample_product].head(10)
print(sample_sales[['Date', 'Product', 'Units_Sold']])
