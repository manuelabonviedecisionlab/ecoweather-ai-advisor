# =============================================================================
# EcoWeather AI Advisor — Smart Climate, Air Quality & Sustainability Assistant
# Copyright (c) 2026 Manuela Bonvie
# Licensed under the All rights reserved License. See LICENSE for details.
# Built with dbv-specs-ops · https://github.com/davidbuenov/dbv-specs-ops
# =============================================================================

import requests
import logging
from typing import Dict, Any, Optional

# Setup logger
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("EcoWeatherAPIClient")

# Local fallbacks database in case geocoding API fails or returns no results
FALLBACK_CITIES: Dict[str, Dict[str, Any]] = {
    "madrid": {"latitude": 40.4165, "longitude": -3.7038, "name": "Madrid", "country": "España"},
    "barcelona": {"latitude": 41.3888, "longitude": 2.159, "name": "Barcelona", "country": "España"},
    "valencia": {"latitude": 39.4698, "longitude": -0.3774, "name": "Valencia", "country": "España"},
    "sevilla": {"latitude": 37.3828, "longitude": -5.9732, "name": "Sevilla", "country": "España"},
    "bilbao": {"latitude": 43.2627, "longitude": -2.9253, "name": "Bilbao", "country": "España"}
}

def get_coordinates(city_name: str) -> Dict[str, Any]:
    """
    Get the latitude, longitude, country, and official name of a city.
    Uses the Open-Meteo Geocoding API with local dictionary fallbacks.
    """
    cleaned_name = city_name.strip().lower()
    
    url = "https://geocoding-api.open-meteo.com/v1/search"
    params = {
        "name": city_name,
        "count": 1,
        "language": "es"
    }
    
    try:
        logger.info(f"Querying geocoding for city: '{city_name}'")
        response = requests.get(url, params=params, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            results = data.get("results")
            if results and len(results) > 0:
                result = results[0]
                return {
                    "latitude": result.get("latitude"),
                    "longitude": result.get("longitude"),
                    "name": result.get("name"),
                    "country": result.get("country", "España")
                }
            else:
                logger.warning(f"No results found for '{city_name}' on Open-Meteo Geocoding. Checking local fallbacks.")
        else:
            logger.error(f"Geocoding API returned status code {response.status_code}. Checking local fallbacks.")
            
    except requests.RequestException as e:
        logger.error(f"Network error querying Geocoding API: {e}. Checking local fallbacks.")

    # Fallback resolution
    for key, city_data in FALLBACK_CITIES.items():
        if key in cleaned_name or cleaned_name in key:
            logger.info(f"Resolved city '{city_name}' to local fallback: {city_data}")
            return city_data
            
    # Default to Madrid if everything fails
    logger.warning(f"Could not resolve '{city_name}'. Defaulting to Madrid.")
    return FALLBACK_CITIES["madrid"]


def get_weather_forecast(lat: float, lon: float) -> Dict[str, Any]:
    """
    Query the Open-Meteo Weather Forecast API for daily and hourly climate data.
    """
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": lat,
        "longitude": lon,
        "current_weather": "true",
        "hourly": "temperature_2m,relative_humidity_2m,wind_speed_10m,direct_radiation",
        "daily": "temperature_2m_max,temperature_2m_min,shortwave_radiation_sum",
        "timezone": "auto"
    }
    
    try:
        logger.info(f"Querying weather forecast for coordinates: ({lat}, {lon})")
        response = requests.get(url, params=params, timeout=10)
        if response.status_code == 200:
            return response.json()
        else:
            logger.error(f"Weather Forecast API returned status code {response.status_code}")
            response.raise_for_status()
    except requests.RequestException as e:
        logger.error(f"Network error querying Forecast API: {e}")
        raise e


def get_air_quality(lat: float, lon: float) -> Dict[str, Any]:
    """
    Query the Open-Meteo Air Quality API for hourly atmospheric pollutant metrics.
    """
    url = "https://air-quality-api.open-meteo.com/v1/air-quality"
    params = {
        "latitude": lat,
        "longitude": lon,
        "hourly": "pm2_5,nitrogen_dioxide,european_aqi",
        "timezone": "auto"
    }
    
    try:
        logger.info(f"Querying air quality for coordinates: ({lat}, {lon})")
        response = requests.get(url, params=params, timeout=10)
        if response.status_code == 200:
            return response.json()
        else:
            logger.error(f"Air Quality API returned status code {response.status_code}")
            response.raise_for_status()
    except requests.RequestException as e:
        logger.error(f"Network error querying Air Quality API: {e}")
        raise e


def fetch_and_clean_data(city_name: str) -> Dict[str, Any]:
    """
    Orchestrates the coordinates, forecast, and air quality queries, returning 
    a cleaned, unified data dictionary optimized for Streamlit consumption.
    If the APIs fail, it handles the exception gracefully by returning mock or default structures.
    """
    coords = get_coordinates(city_name)
    lat, lon = coords["latitude"], coords["longitude"]
    
    result = {
        "success": True,
        "error_message": "",
        "city": coords["name"],
        "country": coords["country"],
        "latitude": lat,
        "longitude": lon,
        "current": {},
        "hourly": {},
        "daily": {}
    }
    
    try:
        forecast_data = get_weather_forecast(lat, lon)
        air_data = get_air_quality(lat, lon)
        
        # Parse current weather parameters
        current = forecast_data.get("current_weather", {})
        result["current"] = {
            "temperature": current.get("temperature"),
            "wind_speed": current.get("windspeed"),
            "wind_direction": current.get("winddirection"),
            "weather_code": current.get("weathercode"),
            "time": current.get("time")
        }
        
        # Compile hourly parameters
        forecast_hourly = forecast_data.get("hourly", {})
        air_hourly = air_data.get("hourly", {})
        
        result["hourly"] = {
            "time": forecast_hourly.get("time", []),
            "temperature": forecast_hourly.get("temperature_2m", []),
            "humidity": forecast_hourly.get("relative_humidity_2m", []),
            "wind_speed": forecast_hourly.get("wind_speed_10m", []),
            "direct_radiation": forecast_hourly.get("direct_radiation", []),
            "pm2_5": air_hourly.get("pm2_5", []),
            "no2": air_hourly.get("nitrogen_dioxide", []),
            "aqi": air_hourly.get("european_aqi", [])
        }
        
        # Calculate current humidity, direct radiation, and air quality parameters 
        # from the closest matching hour in the hourly schedules (usually index 0 or index matching time)
        # For simplicity, we search for the current hour index or use current_weather values where possible.
        # Streamlit metrics will display these values directly.
        hourly_times = result["hourly"]["time"]
        current_time_str = current.get("time")
        
        # Find index of current hour
        curr_idx = 0
        if current_time_str in hourly_times:
            curr_idx = hourly_times.index(current_time_str)
            
        result["current"]["humidity"] = result["hourly"]["humidity"][curr_idx] if len(result["hourly"]["humidity"]) > curr_idx else None
        result["current"]["direct_radiation"] = result["hourly"]["direct_radiation"][curr_idx] if len(result["hourly"]["direct_radiation"]) > curr_idx else 0.0
        result["current"]["pm2_5"] = result["hourly"]["pm2_5"][curr_idx] if len(result["hourly"]["pm2_5"]) > curr_idx else None
        result["current"]["no2"] = result["hourly"]["no2"][curr_idx] if len(result["hourly"]["no2"]) > curr_idx else None
        result["current"]["aqi"] = result["hourly"]["aqi"][curr_idx] if len(result["hourly"]["aqi"]) > curr_idx else None
        
        # Compile daily parameters
        forecast_daily = forecast_data.get("daily", {})
        result["daily"] = {
            "time": forecast_daily.get("time", []),
            "temp_max": forecast_daily.get("temperature_2m_max", []),
            "temp_min": forecast_daily.get("temperature_2m_min", []),
            "solar_radiation_sum": forecast_daily.get("shortwave_radiation_sum", [])
        }
        
    except Exception as e:
        logger.error(f"Failed to orchestrate and clean data for '{city_name}': {e}")
        result["success"] = False
        result["error_message"] = str(e)
        
        # Return fallback mock structure to prevent Streamlit components from crashing
        result["current"] = {
            "temperature": 20.0,
            "wind_speed": 10.0,
            "wind_direction": 180,
            "weather_code": 0,
            "time": "2026-06-25T12:00",
            "humidity": 50,
            "direct_radiation": 150.0,
            "pm2_5": 8.0,
            "no2": 15.0,
            "aqi": 25
        }
        result["hourly"] = {
            "time": [f"2026-06-25T{h:02d}:00" for h in range(24)],
            "temperature": [20.0 + (5.0 * (12 - abs(12-h))/12) for h in range(24)],
            "humidity": [50 + (10 * (h - 12)/12) for h in range(24)],
            "wind_speed": [10.0 for _ in range(24)],
            "direct_radiation": [0.0 if h < 6 or h > 18 else 300 * (1 - abs(12-h)/6) for h in range(24)],
            "pm2_5": [8.0 for _ in range(24)],
            "no2": [15.0 for _ in range(24)],
            "aqi": [25 for _ in range(24)]
        }
        result["daily"] = {
            "time": ["2026-06-25", "2026-06-26", "2026-06-27", "2026-06-28", "2026-06-29", "2026-06-30", "2026-07-01"],
            "temp_max": [25.0, 26.0, 24.0, 23.0, 25.0, 27.0, 28.0],
            "temp_min": [15.0, 16.0, 14.0, 13.0, 14.0, 15.0, 16.0],
            "solar_radiation_sum": [20.0, 21.0, 18.0, 15.0, 19.0, 22.0, 23.0]
        }
        
    return result
