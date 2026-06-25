# =============================================================================
# EcoWeather AI Advisor — Smart Climate, Air Quality & Sustainability Assistant
# Copyright (c) 2026 Manuela Bonvie
# Licensed under the All rights reserved License. See LICENSE for details.
# Built with dbv-specs-ops · https://github.com/davidbuenov/dbv-specs-ops
# =============================================================================

import requests
import logging
from typing import Dict, Any

logger = logging.getLogger("EcoWeatherAPIClient")

# Local backup coordinates database to prevent crashes during rate-limiting or network downtime
FALLBACK_CITIES: Dict[str, Dict[str, Any]] = {
    "malaga": {"latitude": 36.7213, "longitude": -4.4214, "name": "Málaga", "country": "España"},
    "madrid": {"latitude": 40.4165, "longitude": -3.7038, "name": "Madrid", "country": "España"},
    "barcelona": {"latitude": 41.3888, "longitude": 2.159, "name": "Barcelona", "country": "España"},
    "valencia": {"latitude": 39.4698, "longitude": -0.3774, "name": "Valencia", "country": "España"},
    "sevilla": {"latitude": 37.3828, "longitude": -5.9732, "name": "Sevilla", "country": "España"},
    "bilbao": {"latitude": 43.2627, "longitude": -2.9253, "name": "Bilbao", "country": "España"},
    "marbella": {"latitude": 36.5099, "longitude": -4.8864, "name": "Marbella", "country": "España"},
    "london": {"latitude": 51.5074, "longitude": -0.1278, "name": "London", "country": "United Kingdom"},
    "berlin": {"latitude": 52.5200, "longitude": 13.4050, "name": "Berlin", "country": "Germany"}
}

def get_coordinates(city_name: str) -> Dict[str, Any]:
    """
    Retrieves latitude and longitude for a city name via Open-Meteo Geocoding API.
    If it fails, returns the coordinates from local fallbacks list.
    """
    cleaned_name = city_name.strip().lower()
    url = "https://geocoding-api.open-meteo.com/v1/search"
    params = {
        "name": city_name,
        "count": 1,
        "language": "es"
    }
    
    try:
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
                logger.warning(f"City '{city_name}' not found in Open-Meteo Geocoding. Checking local fallbacks.")
        else:
            logger.error(f"Geocoding API status code {response.status_code}. Checking local fallbacks.")
    except Exception as e:
        logger.error(f"Error querying Geocoding API: {e}. Checking local fallbacks.")

    # Match in local fallback database
    for key, city_data in FALLBACK_CITIES.items():
        if key in cleaned_name or cleaned_name in key:
            return city_data
            
    # Default fallback
    return FALLBACK_CITIES["madrid"]

def get_weather_forecast(lat: float, lon: float) -> Dict[str, Any]:
    """
    Queries the Open-Meteo Weather Forecast API.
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
    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    return response.json()

def get_air_quality(lat: float, lon: float) -> Dict[str, Any]:
    """
    Queries the Open-Meteo Air Quality API.
    """
    url = "https://air-quality-api.open-meteo.com/v1/air-quality"
    params = {
        "latitude": lat,
        "longitude": lon,
        "hourly": "pm2_5,nitrogen_dioxide,european_aqi",
        "timezone": "auto"
    }
    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    return response.json()
