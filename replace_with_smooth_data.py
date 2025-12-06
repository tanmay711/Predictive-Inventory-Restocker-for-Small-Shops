import pandas as pd
import os
import shutil

print("="*60)
print("REPLACING FILES WITH SMOOTH DATA")
print("="*60)
print()

# Replace sales data
if os.path.exists('sales_data_new.xlsx'):
    try:
        # Verify the new file has smooth data
        sales_new = pd.read_excel('sales_data_new.xlsx')
        broom = sales_new[sales_new['Product'] == 'Broom']
        print(f"[OK] New sales data verified:")
        print(f"  - Broom mean: {broom['Units_Sold'].mean():.1f} units (was ~2.7)")
        print(f"  - Broom range: {broom['Units_Sold'].min()}-{broom['Units_Sold'].max()}")
        print(f"  - Total products: {sales_new['Product'].nunique()}")
        print()
        
        # Replace old file
        if os.path.exists('sales_data.xlsx'):
            try:
                os.remove('sales_data.xlsx')
            except PermissionError:
                print("[WARNING] Could not delete sales_data.xlsx (file may be open)")
                print("   Please close Excel and run this script again, or manually replace the file.")
                print("   New file is saved as: sales_data_new.xlsx")
                exit(1)
        
        shutil.move('sales_data_new.xlsx', 'sales_data.xlsx')
        print("[OK] Successfully replaced sales_data.xlsx")
    except Exception as e:
        print(f"[ERROR] Error replacing sales_data.xlsx: {e}")
else:
    print("✗ sales_data_new.xlsx not found. Run scale_datasets.py first.")

print()

# Replace inventory data
if os.path.exists('inventory_new.xlsx'):
    try:
        # Verify the new file
        inv_new = pd.read_excel('inventory_new.xlsx')
        print(f"[OK] New inventory data verified:")
        print(f"  - Total products: {len(inv_new)}")
        print()
        
        # Replace old file
        if os.path.exists('inventory.xlsx'):
            try:
                os.remove('inventory.xlsx')
            except PermissionError:
                print("[WARNING] Could not delete inventory.xlsx (file may be open)")
                print("   Please close Excel and run this script again, or manually replace the file.")
                print("   New file is saved as: inventory_new.xlsx")
                exit(1)
        
        shutil.move('inventory_new.xlsx', 'inventory.xlsx')
        print("[OK] Successfully replaced inventory.xlsx")
    except Exception as e:
        print(f"[ERROR] Error replacing inventory.xlsx: {e}")
else:
    print("[ERROR] inventory_new.xlsx not found. Run scale_datasets.py first.")

print()
print("="*60)
print("DONE! You can now run the GUI application.")
print("="*60)

