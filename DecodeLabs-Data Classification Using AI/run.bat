@echo off
REM Run Script for Data Classification Web Application
REM This script activates the virtual environment and runs the Flask app

echo.
echo ============================================================
echo   Data Classification Using AI - Web Application
echo ============================================================
echo.

REM Check if virtual environment exists
if not exist ".venv\Scripts\activate.bat" (
    echo Virtual environment not found. Creating one...
    python -m venv .venv
)

REM Activate virtual environment
echo Activating virtual environment...
call .venv\Scripts\activate.bat

REM Install requirements
echo Installing/updating dependencies...
pip install -r requirements.txt > nul 2>&1

REM Run the Flask app
echo.
echo Starting the web application...
echo.
python app.py

pause
