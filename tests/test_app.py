# =============================================================================
# EcoWeather AI Advisor — Smart Climate, Air Quality & Sustainability Assistant
# Copyright (c) 2026 Manuela Bonvie
# Licensed under the All rights reserved License. See LICENSE for details.
# Built with dbv-specs-ops · https://github.com/davidbuenov/dbv-specs-ops
# =============================================================================

import unittest
import sys
import os

# Append src directory to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src import utils, api_client, llm_advisor

class TestEcoWeatherUtilities(unittest.TestCase):
    
    def test_calculate_aqi_level(self):
        # Good/Excellent conditions
        self.assertEqual(utils.calculate_aqi_level(5.0, 10.0), "Excelente")
        
        # Good conditions
        self.assertEqual(utils.calculate_aqi_level(15.0, 30.0), "Bueno")
        
        # Moderate conditions
        self.assertEqual(utils.calculate_aqi_level(22.0, 50.0), "Moderado")
        
        # Poor conditions
        self.assertEqual(utils.calculate_aqi_level(30.0, 130.0), "Deficiente")
        
        # Very poor conditions
        self.assertEqual(utils.calculate_aqi_level(60.0, 240.0), "Muy Deficiente")

    def test_clean_weather_data_handles_empty(self):
        cleaned = utils.clean_weather_data({})
        self.assertIn("current", cleaned)
        self.assertEqual(cleaned["current"]["temperature"], 0.0)
        self.assertTrue(cleaned["hourly_df"].empty)
        self.assertTrue(cleaned["daily_df"].empty)

    def test_clean_weather_data_with_values(self):
        raw = {
            "current_weather": {
                "temperature": 18.5,
                "wind_speed": 10.0,
                "weathercode": 2,
                "time": "2026-06-25T12:00"
            },
            "hourly": {
                "time": ["2026-06-25T12:00", "2026-06-25T13:00"],
                "temperature_2m": [18.5, 19.0],
                "relative_humidity_2m": [60, 58],
                "wind_speed_10m": [10.0, 11.0],
                "direct_radiation": [100.0, 120.0]
            },
            "daily": {
                "time": ["2026-06-25"],
                "temperature_2m_max": [22.0],
                "temperature_2m_min": [12.0],
                "shortwave_radiation_sum": [15.0]
            }
        }
        cleaned = utils.clean_weather_data(raw)
        self.assertEqual(cleaned["current"]["temperature"], 18.5)
        self.assertEqual(len(cleaned["hourly_df"]), 2)
        self.assertEqual(len(cleaned["daily_df"]), 1)
        self.assertEqual(cleaned["daily_df"]["temp_max"].iloc[0], 22.0)

    def test_geocoding_fallback(self):
        # Invalid city must fall back to Madrid or default list match
        coord = api_client.get_coordinates("CiudadInexistente123")
        self.assertEqual(coord["name"], "Madrid")
        
        # Approximate names should match predefined dictionary keys
        coord_barc = api_client.get_coordinates("barcel")
        self.assertEqual(coord_barc["name"], "Barcelona")

    def test_local_rules_engine(self):
        context = {
            "ciudad": "Madrid",
            "pais": "España",
            "tiempo_actual": {
                "temperature": 25.0,
                "wind_speed": 10.0,
                "humidity": 45,
                "direct_radiation": 200.0
            },
            "calidad_aire_actual": {
                "pm2_5": 8.0,
                "no2": 15.0,
                "aqi_level": "Excelente"
            },
            "pronostico_semanal_diario": {
                "time": ["2026-06-25"],
                "temp_max": [27.0],
                "temp_min": [15.0],
                "solar_radiation_sum": [24.0]
            }
        }
        
        # Test Solar advice
        sol_resp = llm_advisor.run_local_rules_engine("¿Es buen día para paneles solares?", context)
        self.assertIn("solar", sol_resp.lower())
        self.assertIn("fotovoltaica", sol_resp.lower())
        
        # Test Health advice
        health_resp = llm_advisor.run_local_rules_engine("Tengo asma, ¿puedo salir?", context)
        self.assertIn("salud", health_resp.lower())
        
        # Test EV charging
        ev_resp = llm_advisor.run_local_rules_engine("¿Cuándo cargo mi vehículo eléctrico?", context)
        self.assertIn("2026-06-25", ev_resp.lower())

if __name__ == "__main__":
    unittest.main()
