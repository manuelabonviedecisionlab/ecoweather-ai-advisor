@echo off
echo ==========================================
echo Stopping EcoWeather AI Advisor Streamlit instances...
echo ==========================================

taskkill /f /im python.exe /fi "WINDOWTITLE eq Streamlit" >nul 2>&1
taskkill /f /im streamlit.exe >nul 2>&1

echo [INFO] Application stopped successfully.
pause
