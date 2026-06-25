@echo off
:: =============================================================================
:: EcoWeather AI Advisor — Smart Climate, Air Quality & Sustainability Assistant
:: Copyright (c) 2026 Manuela Bonvie
:: Licensed under the All rights reserved License. See LICENSE for details.
:: Built with dbv-specs-ops · https://github.com/davidbuenov/dbv-specs-ops
:: =============================================================================
echo Levantando el servidor local de Streamlit para EcoWeather AI Advisor...
call venv\Scripts\activate.bat
streamlit run app.py
pause
