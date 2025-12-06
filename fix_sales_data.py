import pandas as pd
import os
import shutil

print("="*70)
print("FIXING SALES DATA - Replacing with smooth data")
print("="*70)
print()

# Check current sales_data.xlsx
if os.path.exists('sales_data.xlsx'):
    try:
        old_data = pd.read_excel('sales_data.xlsx')
        broom_old = old_data[old_data['Product'] == 'Broom']
        print(f"Current sales_data.xlsx:")
        print(f"  Broom mean: {broom_old['Units_Sold'].mean():.1f} units")
        print(f"  Broom range: {broom_old['Units_Sold'].min()}-{broom_old['Units_Sold'].max()}")
        print()
    except Exception as e:
        print(f"Could not read sales_data.xlsx: {e}")
        print()

# Check new file
if os.path.exists('sales_data_new.xlsx'):
    try:
        new_data = pd.read_excel('sales_data_new.xlsx')
        broom_new = new_data[new_data['Product'] == 'Broom']
        print(f"sales_data_new.xlsx (smooth data):")
        print(f"  Broom mean: {broom_new['Units_Sold'].mean():.1f} units")
        print(f"  Broom range: {broom_new['Units_Sold'].min()}-{broom_new['Units_Sold'].max()}")
        print()
        
        # Try to replace
        print("Attempting to replace sales_data.xlsx...")
        try:
            # Backup old file
            if os.path.exists('sales_data.xlsx'):
                if os.path.exists('sales_data_backup.xlsx'):
                    os.remove('sales_data_backup.xlsx')
                shutil.copy('sales_data.xlsx', 'sales_data_backup.xlsx')
                print("  Created backup: sales_data_backup.xlsx")
            
            # Remove old file
            if os.path.exists('sales_data.xlsx'):
                os.remove('sales_data.xlsx')
            
            # Copy new file
            shutil.copy('sales_data_new.xlsx', 'sales_data.xlsx')
            print("  [SUCCESS] Replaced sales_data.xlsx with smooth data!")
            
            # Verify
            verify = pd.read_excel('sales_data.xlsx')
            broom_verify = verify[verify['Product'] == 'Broom']
            print(f"\n  Verification - Broom mean: {broom_verify['Units_Sold'].mean():.1f} units")
            print("  [OK] File replacement successful!")
            
        except PermissionError:
            print("  [ERROR] Cannot replace file - it's open in Excel or another program")
            print("  Please close Excel and run this script again")
            print("  Or manually copy sales_data_new.xlsx to sales_data.xlsx")
        except Exception as e:
            print(f"  [ERROR] {e}")
            
    except Exception as e:
        print(f"Could not read sales_data_new.xlsx: {e}")
else:
    print("[ERROR] sales_data_new.xlsx not found!")
    print("Run: python scale_datasets.py")

print()
print("="*70)
print("Cleaning up temporary files...")
print("="*70)

# Clean up temp files
for temp_file in ['sales_data_temp.xlsx']:
    if os.path.exists(temp_file):
        try:
            os.remove(temp_file)
            print(f"  Removed: {temp_file}")
        except:
            print(f"  Could not remove: {temp_file}")

print()
print("Done!")


