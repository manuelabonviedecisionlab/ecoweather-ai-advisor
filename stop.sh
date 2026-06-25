#!/bin/bash
# ==========================================
# Stopping EcoWeather AI Advisor...
# ==========================================

echo "[INFO] Stopping Streamlit application instances..."
pkill -f "streamlit run app.py"

echo "[INFO] Application stopped."
