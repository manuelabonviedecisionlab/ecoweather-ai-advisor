# =============================================================================
# EcoWeather AI Advisor — Smart Climate, Air Quality & Sustainability Assistant
# Copyright (c) 2026 Manuela Bonvie
# Licensed under the All rights reserved License. See LICENSE for details.
# Built with dbv-specs-ops · https://github.com/davidbuenov/dbv-specs-ops
# =============================================================================

import sys
import os
import unittest

# Append the project root to sys.path so we can import src modules
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.api_client import get_coordinates, fetch_and_clean_data
from src.llm_advisor import generate_local_fallback_response

class TestEcoWeatherClientAndLLM(unittest.TestCase):

    def test_geocoding_success_or_fallback(self):
        """Test geocoding for a known city (Madrid) resolves correctly."""
        coords = get_coordinates("Madrid")
        self.assertIn("latitude", coords)
        self.assertIn("longitude", coords)
        self.assertIn("name", coords)
        self.assertEqual(coords["name"].lower(), "madrid")

    def test_geocoding_unknown_city_fallback(self):
        """Test that an unknown city name falls back to Madrid coordinates."""
        coords = get_coordinates("CityThatDoesNotExist12345")
        self.assertEqual(coords["name"], "Madrid")
        self.assertAlmostEqual(coords["latitude"], 40.4165, places=2)

    def test_fetch_and_clean_data_structure(self):
        """Test fetch_and_clean_data returns required keys even under errors."""
        cleaned = fetch_and_clean_data("Barcelona")
        self.assertIn("success", cleaned)
        self.assertIn("city", cleaned)
        self.assertIn("current", cleaned)
        self.assertIn("hourly", cleaned)
        self.assertIn("daily", cleaned)
        
        # Verify nested keys
        self.assertIn("temperature", cleaned["current"])
        self.assertIn("wind_speed", cleaned["current"])
        self.assertIn("humidity", cleaned["current"])
        self.assertIn("pm2_5", cleaned["current"])
        self.assertIn("no2", cleaned["current"])

    def test_local_fallback_solar_query(self):
        """Test local fallback engine responds correctly to solar energy queries."""
        mock_data = {
            "city": "Madrid",
            "current": {"direct_radiation": 250.0},
            "daily": {"solar_radiation_sum": [20.0]*7}
        }
        response = generate_local_fallback_response("¿Es buen día para paneles solares?", mock_data)
        self.assertIn("panel", response.lower())
        self.assertIn("sí, es un buen día", response.lower())

    def test_local_fallback_health_query(self):
        """Test local fallback engine responds to health / asthma queries."""
        mock_data = {
            "city": "Madrid",
            "current": {
                "pm2_5": 20.0,
                "no2": 45.0,
                "aqi": 60
            }
        }
        response = generate_local_fallback_response("¿Qué precauciones debería tomar con asma?", mock_data)
        self.assertIn("asma", response.lower())
        self.assertIn("limit", response.lower() or "precaución" in response.lower() or "riesgo" in response.lower() or "consejo" in response.lower() or "evitar" in response.lower())

if __name__ == "__main__":
    unittest.main()
