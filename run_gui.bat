@echo off
cd /d "%~dp0"
echo ========================================
echo Enhanced Inventory Predictor GUI
echo Features: Forecast ^& Restock | Model Comparison
echo ========================================
echo.

REM Activate virtual environment
if exist ".venv\Scripts\activate.bat" (
    call .venv\Scripts\activate.bat
    echo Virtual environment activated
) else (
    echo Warning: Virtual environment not found. Using system Python.
)

REM Check dependencies
echo Checking dependencies...
python -c "import pandas, prophet, matplotlib, sklearn, numpy" 2>nul
if errorlevel 1 (
    echo Installing missing dependencies...
    pip install -q -r requirements.txt
)

REM Run the enhanced GUI
echo.
echo Starting Enhanced Inventory Predictor GUI...
echo.
python inventory_predictor_gui.py

pause


