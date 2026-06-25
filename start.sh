#!/bin/bash
# ==========================================
# Starting EcoWeather AI Advisor...
# ==========================================

if [ ! -d "venv" ]; then
    echo "[INFO] Creating virtual environment..."
    python3 -m venv venv
fi

echo "[INFO] Activating virtual environment..."
source venv/bin/activate

echo "[INFO] Verifying and installing dependencies..."
pip install -r requirements.txt

echo "[INFO] Launching Streamlit application..."
streamlit run app.py
