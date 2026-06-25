# =============================================================================
# EcoWeather AI Advisor — Smart Climate, Air Quality & Sustainability Assistant
# Copyright (c) 2026 Manuela Bonvie
# Licensed under the All rights reserved License. See LICENSE for details.
# Built with dbv-specs-ops · https://github.com/davidbuenov/dbv-specs-ops
# =============================================================================

from typing import Dict, Any, List
import pandas as pd
import numpy as np

def clean_weather_data(raw_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Normalizes and cleans the raw data returned by the Open-Meteo Forecast API.
    Ensures safe extractions and default fallbacks if parts of the data are missing.
    """
    cleaned: Dict[str, Any] = {}
    
    # 1. Current Weather
    current = raw_data.get("current_weather", {})
    cleaned["current"] = {
        "temperature": current.get("temperature", 0.0),
        "wind_speed": current.get("wind_speed", 0.0),
        "weathercode": current.get("weathercode", 0),
        "time": current.get("time", "")
    }
    
    # 2. Hourly Data
    hourly = raw_data.get("hourly", {})
    hourly_times = hourly.get("time", [])
    if hourly_times:
        hourly_df = pd.DataFrame({
            "time": pd.to_datetime(hourly_times),
            "temperature": hourly.get("temperature_2m", [0.0] * len(hourly_times)),
            "relative_humidity": hourly.get("relative_humidity_2m", [50] * len(hourly_times)),
            "wind_speed": hourly.get("wind_speed_10m", [0.0] * len(hourly_times)),
            "direct_radiation": hourly.get("direct_radiation", [0.0] * len(hourly_times))
        })
        cleaned["hourly_df"] = hourly_df
    else:
        cleaned["hourly_df"] = pd.DataFrame(columns=["time", "temperature", "relative_humidity", "wind_speed", "direct_radiation"])
        
    # 3. Daily Data
    daily = raw_data.get("daily", {})
    daily_times = daily.get("time", [])
    if daily_times:
        daily_df = pd.DataFrame({
            "date": daily_times,
            "temp_max": daily.get("temperature_2m_max", [0.0] * len(daily_times)),
            "temp_min": daily.get("temperature_2m_min", [0.0] * len(daily_times)),
            "solar_radiation_sum": daily.get("shortwave_radiation_sum", [0.0] * len(daily_times))
        })
        cleaned["daily_df"] = daily_df
    else:
        cleaned["daily_df"] = pd.DataFrame(columns=["date", "temp_max", "temp_min", "solar_radiation_sum"])
        
    return cleaned

def calculate_aqi_level(pm25: float, no2: float) -> str:
    """
    Qualitatively calculates the Air Quality Index (AQI) rating based on European Environment Agency thresholds:
    - PM2.5 (ug/m3): Good (0-10), Fair (10-20), Moderate (20-25), Poor (25-50), Very Poor (50+)
    - NO2 (ug/m3): Good (0-40), Fair (40-90), Moderate (90-120), Poor (120-230), Very Poor (230+)
    Returns: 'Excelente', 'Bueno', 'Moderado', 'Deficiente', 'Muy Deficiente' (in Spanish for direct UI rendering).
    """
    # PM2.5 evaluation
    if pm25 <= 10:
        pm_level = 1  # Excelente/Bueno
    elif pm25 <= 20:
        pm_level = 2  # Aceptable
    elif pm25 <= 25:
        pm_level = 3  # Moderado
    elif pm25 <= 50:
        pm_level = 4  # Deficiente/Pobre
    else:
        pm_level = 5  # Muy Deficiente

    # NO2 evaluation
    if no2 <= 40:
        no2_level = 1
    elif no2 <= 90:
        no2_level = 2
    elif no2 <= 120:
        no2_level = 3
    elif no2 <= 230:
        no2_level = 4
    else:
        no2_level = 5

    max_level = max(pm_level, no2_level)

    levels_map = {
        1: "Excelente",
        2: "Bueno",
        3: "Moderado",
        4: "Deficiente",
        5: "Muy Deficiente"
    }

    return levels_map.get(max_level, "Moderado")

def get_mock_weather_data() -> Dict[str, Any]:
    """
    Generates simulated weather and solar radiation forecast data (7 days)
    to serve as a fallback when the Open-Meteo API is unreachable.
    """
    import datetime
    base_time = datetime.datetime.now()
    hourly_times = []
    hourly_temp = []
    hourly_humidity = []
    hourly_wind = []
    hourly_rad = []
    
    # 168 hours of forecast
    for i in range(168):
        t = base_time + datetime.timedelta(hours=i)
        hourly_times.append(t.strftime("%Y-%m-%dT%H:00"))
        
        # Simulated diurnal temperature swing (peaking at 15:00)
        hour = t.hour
        diurnal = -abs(hour - 15) * 0.8 + 5.0
        hourly_temp.append(20.0 + diurnal)
        
        # Diurnal humidity inverse
        hourly_humidity.append(int(60.0 - diurnal * 2))
        
        # Wind speed fluctuation
        hourly_wind.append(10.0 + (i % 5) * 2.0 + np.sin(i / 10.0) * 5.0)
        
        # Solar radiation peaking at noon/afternoon
        if 6 <= hour <= 19:
            # parabolic radiation peaking at 13:00 at ~600 W/m2
            rad = 600.0 * (1.0 - ((hour - 13.0) / 7.0)**2)
            hourly_rad.append(max(0.0, rad))
        else:
            hourly_rad.append(0.0)
            
    # 7 days of daily aggregates
    daily_times = []
    daily_temp_max = []
    daily_temp_min = []
    daily_rad_sum = []
    
    for i in range(7):
        d = base_time + datetime.timedelta(days=i)
        daily_times.append(d.strftime("%Y-%m-%d"))
        
        # vary days slightly
        daily_temp_max.append(25.0 + (i % 3) * 1.5 - (i % 2) * 1.0)
        daily_temp_min.append(14.0 + (i % 2) * 1.0)
        daily_rad_sum.append(18.0 + (i % 4) * 2.0) # MJ/m2
        
    return {
        "current_weather": {
            "temperature": 22.5,
            "wind_speed": 12.5,
            "weathercode": 1,
            "time": base_time.strftime("%Y-%m-%dT%H:00")
        },
        "hourly": {
            "time": hourly_times,
            "temperature_2m": hourly_temp,
            "relative_humidity_2m": hourly_humidity,
            "wind_speed_10m": hourly_wind,
            "direct_radiation": hourly_rad
        },
        "daily": {
            "time": daily_times,
            "temperature_2m_max": daily_temp_max,
            "temperature_2m_min": daily_temp_min,
            "shortwave_radiation_sum": daily_rad_sum
        }
    }

def get_mock_air_quality_data() -> Dict[str, Any]:
    """
    Generates simulated air quality data (7 days hourly)
    to serve as a fallback when the Open-Meteo Air Quality API is unreachable.
    """
    import datetime
    base_time = datetime.datetime.now()
    hourly_times = []
    hourly_pm25 = []
    hourly_no2 = []
    hourly_aqi = []
    
    for i in range(168):
        t = base_time + datetime.timedelta(hours=i)
        hourly_times.append(t.strftime("%Y-%m-%dT%H:00"))
        
        # PM2.5 peaks in morning/evening rush hour (8:00, 20:00)
        hour = t.hour
        pm_val = 8.0 + max(0.0, 5.0 - abs(hour - 8)) + max(0.0, 5.0 - abs(hour - 20))
        hourly_pm25.append(pm_val)
        
        # NO2 peaks in similar pattern
        no2_val = 20.0 + max(0.0, 15.0 - abs(hour - 8)) + max(0.0, 15.0 - abs(hour - 20))
        hourly_no2.append(no2_val)
        
        # European AQI maps roughly (1=Excellent, 2=Good...)
        hourly_aqi.append(2 if pm_val > 10 or no2_val > 40 else 1)
        
    return {
        "hourly": {
            "time": hourly_times,
            "pm2_5": hourly_pm25,
            "nitrogen_dioxide": hourly_no2,
            "european_aqi": hourly_aqi
        }
    }


