import pandas as pd
import random

# Load inventory
inv = pd.read_excel('inventory.xlsx')

# Select some products to have low stock (let's pick 5 random products)
products_to_modify = random.sample(inv['Product'].tolist(), 5)

print("Modifying these products to have low stock:")
for product in products_to_modify:
    print(f"  - {product}")

# Set low stock levels for selected products
for idx, row in inv.iterrows():
    if row['Product'] in products_to_modify:
        # Set current stock to be below minimum threshold
        inv.loc[idx, 'Current_Stock'] = int(row['Min_Threshold'] * 0.5)  # 50% of threshold

# Save updated inventory
inv.to_excel('inventory.xlsx', index=False)
print("\nInventory updated! Some products now have insufficient stock.")
print("\nRun check_stock_status.py to see which products need restocking.")


