import pandas as pd
from prophet import Prophet
import matplotlib.pyplot as plt

# --- Load sales data ---
df = pd.read_excel('sales_data.xlsx')
df['Date'] = pd.to_datetime(df['Date'])

available_products = df['Product'].unique()
print('Available products:', available_products)

selected_product = input('Enter the product you want to forecast (e.g., Shampoo): ').strip().lower()

# Filter data for selected product
product_data = df[df['Product'].str.strip().str.lower() == selected_product]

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

    print('Demand forecast for next 7 days of', selected_product)
    print(future_forecast)

    # --- Plot historical + forecast ---
    plt.figure(figsize=(10, 6))
    plt.plot(prophetdf['ds'], prophetdf['y'], label='Historical Sales', marker='o')
    plt.plot(future_forecast['ds'], future_forecast['yhat'], label='Forecasted Sales', marker='x', color='red')
    plt.xlabel('Date')
    plt.ylabel('Units Sold')
    plt.title(f"Sales Forecast for {selected_product.capitalize()}")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()
