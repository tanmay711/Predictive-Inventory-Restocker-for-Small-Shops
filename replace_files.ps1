# Script to replace old files with new smooth data files
# Close Excel first before running this!

Write-Host "Replacing old files with new smooth data files..."
Write-Host ""

if (Test-Path "sales_data_new.xlsx") {
    if (Test-Path "sales_data.xlsx") {
        Remove-Item "sales_data.xlsx" -Force -ErrorAction SilentlyContinue
    }
    Copy-Item "sales_data_new.xlsx" "sales_data.xlsx" -Force
    Remove-Item "sales_data_new.xlsx"
    Write-Host "✓ Replaced sales_data.xlsx with smooth data"
} else {
    Write-Host "✗ sales_data_new.xlsx not found"
}

if (Test-Path "inventory_new.xlsx") {
    if (Test-Path "inventory.xlsx") {
        Remove-Item "inventory.xlsx" -Force -ErrorAction SilentlyContinue
    }
    Copy-Item "inventory_new.xlsx" "inventory.xlsx" -Force
    Remove-Item "inventory_new.xlsx"
    Write-Host "✓ Replaced inventory.xlsx with updated data"
} else {
    Write-Host "✗ inventory_new.xlsx not found"
}

Write-Host ""
Write-Host "Done! You can now run the GUI application."


