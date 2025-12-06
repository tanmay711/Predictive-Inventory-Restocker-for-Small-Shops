import pandas as pd

print("="*70)
print("VERIFICATION - Checking current sales_data.xlsx")
print("="*70)
print()

sales = pd.read_excel('sales_data.xlsx')
broom = sales[sales['Product'] == 'Broom']

print(f"Broom Statistics:")
print(f"  Mean: {broom['Units_Sold'].mean():.1f} units")
print(f"  Range: {broom['Units_Sold'].min()}-{broom['Units_Sold'].max()}")
print(f"  Std Dev: {broom['Units_Sold'].std():.1f}")
print()

print("First 15 days of Broom sales:")
print(broom.head(15)[['Date', 'Units_Sold']].to_string(index=False))
print()

if broom['Units_Sold'].mean() > 20:
    print("[SUCCESS] Sales data has been updated with smooth, larger numbers!")
    print("You can now run the GUI and see smoother graphs.")
else:
    print("[WARNING] Sales data still shows small numbers.")
    print("Mean should be > 20 units for Broom. Current mean:", broom['Units_Sold'].mean())


