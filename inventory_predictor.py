import pandas as pd
from prophet import Prophet
import matplotlib.pyplot as plt
from datetime import datetime

# Load Data 
sales_df = pd.read_excel('sales_data.xlsx')
sales_df['Date'] = pd.to_datetime(sales_df['Date'])

inv_df = pd.read_excel('inventory.xlsx')

# Ensure Last_Updated column exists
if 'Last_Updated' not in inv_df.columns:
    inv_df['Last_Updated'] = pd.to_datetime("2025-09-20")
else:
    inv_df['Last_Updated'] = pd.to_datetime(inv_df['Last_Updated'])

# Ensure Safety_Buffer column exists
if 'Safety_Buffer' not in inv_df.columns:
    inv_df['Safety_Buffer'] = 0  # default no buffer

available_products = inv_df['Product'].unique()
print("Available products:", available_products)

selected_product = input("Enter the product you want to forecast: ").strip().lower()

# --- Step 1: Deduct recent sales ---
last_updated = inv_df.loc[
    inv_df['Product'].str.lower() == selected_product, 'Last_Updated'
].values[0]
last_updated = pd.to_datetime(last_updated)

recent_sales = sales_df[
    (sales_df['Product'].str.lower() == selected_product) &
    (sales_df['Date'] > last_updated)
]['Units_Sold'].sum()

if recent_sales > 0:
    print(f"\n {recent_sales} units of {selected_product} sold since {last_updated.date()}.")
    inv_df.loc[
        inv_df['Product'].str.lower() == selected_product, 'Current_Stock'
    ] -= recent_sales

inv_df['Current_Stock'] = inv_df['Current_Stock'].clip(lower=0)

# --- Step 2: Forecast Demand ---
product_data = sales_df[sales_df['Product'].str.lower() == selected_product]

if len(product_data) < 5:
    print(f"Not enough data for {selected_product}. Please add more sales history.")
else:
    # Prepare DataFrame for Prophet
    prophetdf = product_data.rename(columns={'Date': 'ds', 'Units_Sold': 'y'})[['ds', 'y']]

    # Train Prophet model
    model = Prophet(daily_seasonality=False, weekly_seasonality=True, changepoint_prior_scale=0.05)
    model.fit(prophetdf)

    # Forecast next 7 days
    future = model.make_future_dataframe(periods=7)
    forecast = model.predict(future)
    future_forecast = forecast.tail(7)[['ds', 'yhat']]
    future_forecast['yhat'] = future_forecast['yhat'].apply(lambda x: max(0, round(x)))

    print(f"\n Forecasted demand for next 7 days of {selected_product}:")
    print(future_forecast)

    # --- Step 3: Dynamic Restock ---
    current_stock = inv_df.loc[
        inv_df['Product'].str.lower() == selected_product, 'Current_Stock'
    ].values[0]
    min_threshold = inv_df.loc[
        inv_df['Product'].str.lower() == selected_product, 'Min_Threshold'
    ].values[0]
    safety_buffer = inv_df.loc[
        inv_df['Product'].str.lower() == selected_product, 'Safety_Buffer'
    ].values[0]

    total_predicted = future_forecast['yhat'].sum()
    
    # Calculate restock quantity considering both forecast and minimum threshold
    # We need at least enough to meet the minimum threshold OR the forecasted demand + buffer
    forecast_needed = total_predicted + safety_buffer
    min_needed = max(min_threshold, forecast_needed)
    restock_qty = max(0, min_needed - current_stock)
    
    # Check if restock is needed
    needs_restock = current_stock < min_threshold or restock_qty > 0

    print(f"\n Current stock: {current_stock}")
    print(f" Forecasted demand + buffer: {int(total_predicted + safety_buffer)}")
    print(f" Minimum threshold: {int(min_threshold)}")

    if needs_restock:
        print(f" Restock needed: {int(restock_qty)} units of {selected_product}")
        if current_stock < min_threshold:
            print(f" Reason: Current stock ({int(current_stock)}) is below minimum threshold ({int(min_threshold)})")
        inv_df.loc[
            inv_df['Product'].str.lower() == selected_product, 'Current_Stock'
        ] += restock_qty
    else:
        print(f"Stock is sufficient for {selected_product}")

    # --- Step 4: Update Last_Updated ---
    today = pd.to_datetime(datetime.today())  # ensure datetime type
    inv_df.loc[
        inv_df['Product'].str.lower() == selected_product, 'Last_Updated'
    ] = today

    # Save updated inventory back to Excel
    inv_df.to_excel('inventory.xlsx', index=False)

    # --- Step 5: Plot (old simple style) ---
    plt.figure(figsize=(10, 6))
    plt.plot(prophetdf['ds'], prophetdf['y'], label='Historical Sales', marker='o')
    plt.plot(future_forecast['ds'], future_forecast['yhat'], label='Forecasted Sales', marker='x', color='red')
    plt.xlabel('Date')
    plt.ylabel('Units Sold')
    plt.title(f"Sales Forecast for {selected_product.capitalize()}")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show(block=True)  # ensures the plot window opens
    