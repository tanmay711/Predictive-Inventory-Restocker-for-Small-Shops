import pandas as pd

sales = pd.read_excel('sales_data.xlsx')
broom = sales[sales['Product'] == 'Broom']

print("Broom sales - Checking for steady increase trend:")
print("="*60)
print(broom.head(20)[['Date', 'Units_Sold']].to_string(index=False))
print()

first_half = broom.head(len(broom)//2)['Units_Sold'].mean()
second_half = broom.tail(len(broom)//2)['Units_Sold'].mean()
trend = second_half - first_half

print(f"First half average: {first_half:.1f} units")
print(f"Second half average: {second_half:.1f} units")
print(f"Trend: {trend:+.1f} units (positive = increasing, negative = decreasing)")
print()

if abs(trend) > 2:
    print(f"[WARNING] Steady trend detected: {trend:+.1f} units")
    print("Data shows steady increase/decrease - not realistic")
else:
    print("[OK] Data fluctuates around stable mean - realistic!")

print()
print("Checking other products:")
for product in ['Shampoo', 'Soap', 'Toothpaste']:
    prod_data = sales[sales['Product'] == product]
    if len(prod_data) > 0:
        first = prod_data.head(len(prod_data)//2)['Units_Sold'].mean()
        second = prod_data.tail(len(prod_data)//2)['Units_Sold'].mean()
        trend = second - first
        print(f"{product:15s} - Trend: {trend:+.1f} units")


