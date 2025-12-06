import pandas as pd

# Check the new file
try:
    sales = pd.read_excel('sales_data_new.xlsx')
    print("Checking sales_data_new.xlsx:")
except:
    sales = pd.read_excel('sales_data.xlsx')
    print("Checking sales_data.xlsx:")

broom = sales[sales['Product'] == 'Broom']
print('\nBroom sales sample (first 20 days):')
print(broom.head(20)[['Date', 'Units_Sold']].to_string(index=False))
print(f'\nBroom statistics:')
print(f'  Min: {broom["Units_Sold"].min()}')
print(f'  Max: {broom["Units_Sold"].max()}')
print(f'  Mean: {broom["Units_Sold"].mean():.1f}')
print(f'  Std Dev: {broom["Units_Sold"].std():.1f}')
print(f'  Range: {broom["Units_Sold"].max() - broom["Units_Sold"].min()}')
print(f'\nCoefficient of Variation (lower = smoother): {broom["Units_Sold"].std() / broom["Units_Sold"].mean():.3f}')

print('\n' + '='*60)
print('Comparison with other products:')
print('='*60)
for product in ['Shampoo', 'Soap', 'Toothpaste', 'Broom', 'Mop']:
    prod_sales = sales[sales['Product'] == product]
    if len(prod_sales) > 0:
        cv = prod_sales['Units_Sold'].std() / prod_sales['Units_Sold'].mean()
        print(f'{product:15s} - Mean: {prod_sales["Units_Sold"].mean():6.1f}, CV: {cv:.3f}')


