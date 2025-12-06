# PowerShell script to run the Inventory Predictor GUI (Enhanced Version)
cd "$PSScriptRoot"

# Activate virtual environment
if (Test-Path ".venv\Scripts\Activate.ps1") {
    . ".venv\Scripts\Activate.ps1"
    Write-Host "Virtual environment activated" -ForegroundColor Green
} else {
    Write-Host "Warning: Virtual environment not found. Using system Python." -ForegroundColor Yellow
}

# Check if required packages are installed
Write-Host "Checking dependencies..." -ForegroundColor Cyan
python -c "import pandas, prophet, matplotlib, sklearn, numpy; print('All dependencies OK')" 2>&1 | Out-Null
if ($LASTEXITCODE -ne 0) {
    Write-Host "Installing missing dependencies..." -ForegroundColor Yellow
    pip install -q -r requirements.txt
}

# Run the enhanced GUI
Write-Host "Starting Enhanced Inventory Predictor GUI..." -ForegroundColor Green
Write-Host "Features: Forecast & Restock | Model Comparison" -ForegroundColor Cyan
python inventory_predictor_gui.py


