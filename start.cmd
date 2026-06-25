@echo off
echo ==========================================
echo Starting EcoWeather AI Advisor...
echo ==========================================

if not exist venv (
    echo [INFO] Creating virtual environment...
    python -m venv venv
)

echo [INFO] Activating virtual environment...
call venv\Scripts\activate.bat

echo [INFO] Verifying and installing dependencies...
pip install -r requirements.txt

echo [INFO] Launching Streamlit application...
streamlit run app.py

pause
