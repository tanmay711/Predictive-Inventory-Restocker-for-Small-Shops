import pandas as pd
from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import mean_absolute_error
import matplotlib.pyplot as plt
from datetime import datetime

# --- Load Data ---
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

# --- Step 2: Forecast Demand with Decision Tree ---
product_data = sales_df[sales_df['Product'].str.lower() == selected_product]

if len(product_data) < 15:
    print(f"Not enough data for {selected_product}. Please add more sales history.")
else:
    # Create lag features (use past 7 days to predict next day)
    product_data = product_data[['Date', 'Units_Sold']].set_index('Date')
    for lag in range(1, 8):
        product_data[f'lag_{lag}'] = product_data['Units_Sold'].shift(lag)

    product_data = product_data.dropna()

    # Prepare supervised dataset
    X = product_data.drop(columns=['Units_Sold'])
    y = product_data['Units_Sold']

    # Train/Test split (last 7 days = test, rest = train)
    X_train, X_test = X[:-7], X[-7:]
    y_train, y_test = y[:-7], y[-7:]

    # Train Decision Tree model
    model = DecisionTreeRegressor(random_state=42)
    model.fit(X_train, y_train)

    # Forecast next 7 days iteratively
    preds = []
    last_row = X.iloc[-1].values.reshape(1, -1)

    for _ in range(7):
        next_pred = model.predict(last_row)[0]
        preds.append(max(0, round(next_pred)))

        # Shift lags manually
        new_row = last_row.flatten()[1:].tolist() + [next_pred]
        last_row = pd.DataFrame([new_row], columns=X.columns).values

    future_forecast = pd.DataFrame({
        'ds': pd.date_range(start=X.index[-1] + pd.Timedelta(days=1), periods=7, freq='D'),
        'yhat': preds
    })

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
    restock_qty = max(0, total_predicted + safety_buffer - current_stock)

    print(f"\n Current stock: {current_stock}")
    print(f" Forecasted demand + buffer: {int(total_predicted + safety_buffer)}")

    if current_stock < min_threshold or restock_qty > 0:
        print(f" Restock needed: {int(restock_qty)} units of {selected_product}")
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

    # --- Step 5: Plot ---
    plt.figure(figsize=(10, 6))
    plt.plot(y.index, y, label='Historical Sales', marker='o')
    plt.plot(future_forecast['ds'], future_forecast['yhat'], label='Forecasted Sales (DT)', marker='x', color='red')
    plt.xlabel('Date')
    plt.ylabel('Units Sold')
    plt.title(f"Sales Forecast (Decision Tree) for {selected_product.capitalize()}")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show(block=True)
