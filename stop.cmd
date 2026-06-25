@echo off
:: =============================================================================
:: EcoWeather AI Advisor — Smart Climate, Air Quality & Sustainability Assistant
:: Copyright (c) 2026 Manuela Bonvie
:: Licensed under the All rights reserved License. See LICENSE for details.
:: Built with dbv-specs-ops · https://github.com/davidbuenov/dbv-specs-ops
:: =============================================================================
echo Buscando y cerrando procesos locales de Streamlit...
taskkill /IM python.exe /FI "WINDOWTITLE eq streamlit*" /F 2>nul
taskkill /IM streamlit.exe /F 2>nul
echo Servidor detenido.
pause
