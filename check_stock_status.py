import pandas as pd
from datetime import datetime
import numpy as np

# Load data
inv = pd.read_excel('inventory.xlsx')
sales = pd.read_excel('sales_data.xlsx')
sales['Date'] = pd.to_datetime(sales['Date'])
inv['Last_Updated'] = pd.to_datetime(inv['Last_Updated'])

print("="*80)
print("PRODUCTS WITH INSUFFICIENT STOCK")
print("="*80)
print()

insufficient_products = []

for idx, row in inv.iterrows():
    product = row['Product']
    last_upd = row['Last_Updated']
    
    # Calculate recent sales since last update
    recent_sales = sales[
        (sales['Product'] == product) & 
        (sales['Date'] > last_upd)
    ]['Units_Sold'].sum()
    
    # Current stock after deducting recent sales
    current_stock = max(0, row['Current_Stock'] - recent_sales)
    min_thresh = row['Min_Threshold']
    safety_buf = row['Safety_Buffer']
    
    # Estimate 7-day forecast (using average daily sales)
    product_sales = sales[sales['Product'] == product]
    if len(product_sales) > 0:
        avg_daily = product_sales['Units_Sold'].mean()
        forecast_7days = avg_daily * 7
        total_needed = forecast_7days + safety_buf
        restock_needed = max(0, total_needed - current_stock)
        
        # Check if stock is insufficient
        if current_stock < min_thresh or restock_needed > 0:
            insufficient_products.append({
                'product': product,
                'current_stock': current_stock,
                'min_threshold': min_thresh,
                'forecast_7days': forecast_7days,
                'safety_buffer': safety_buf,
                'total_needed': total_needed,
                'restock_needed': restock_needed,
                'recent_sales': recent_sales
            })

if insufficient_products:
    for item in insufficient_products:
        print(f"Product: {item['product']}")
        print(f"   Current Stock: {int(item['current_stock'])} units (after {int(item['recent_sales'])} recent sales)")
        print(f"   Minimum Threshold: {int(item['min_threshold'])} units")
        print(f"   Forecasted 7-day demand: {int(item['forecast_7days'])} units")
        print(f"   Safety Buffer: {int(item['safety_buffer'])} units")
        print(f"   Total Needed: {int(item['total_needed'])} units")
        print(f"   *** RESTOCK NEEDED: {int(item['restock_needed'])} units")
        print()
else:
    print("All products have sufficient stock!")

print("="*80)
print(f"\nTotal products needing restock: {len(insufficient_products)} out of {len(inv)}")

