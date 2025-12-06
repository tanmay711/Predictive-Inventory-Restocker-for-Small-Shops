import pandas as pd
import os
import shutil

print("="*70)
print("REPLACING ALL DATA FILES")
print("="*70)
print()

# Replace sales data
files_to_replace = [
    ('sales_data_temp.xlsx', 'sales_data.xlsx'),
    ('inventory_new.xlsx', 'inventory.xlsx')
]

for new_file, old_file in files_to_replace:
    if os.path.exists(new_file):
        try:
            # Backup old file
            if os.path.exists(old_file):
                backup_name = old_file.replace('.xlsx', '_backup.xlsx')
                if os.path.exists(backup_name):
                    os.remove(backup_name)
                shutil.copy(old_file, backup_name)
                print(f"Backed up: {backup_name}")
            
            # Remove old file
            if os.path.exists(old_file):
                os.remove(old_file)
            
            # Copy new file
            shutil.copy(new_file, old_file)
            print(f"[OK] Replaced {old_file} with {new_file}")
            
            # Remove temp file
            os.remove(new_file)
            print(f"  Removed temporary file: {new_file}")
            
        except PermissionError:
            print(f"[ERROR] Cannot replace {old_file} - file may be open")
            print(f"  Please close Excel and manually copy {new_file} to {old_file}")
        except Exception as e:
            print(f"[ERROR] {e}")
    else:
        print(f"[SKIP] {new_file} not found")

print()
print("="*70)
print("Done!")


