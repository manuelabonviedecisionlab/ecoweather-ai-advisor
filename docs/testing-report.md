# =============================================================================
# EcoWeather AI Advisor — Smart Climate, Air Quality & Sustainability Assistant
# Copyright (c) 2026 Manuela Bonvie
# Licensed under the All rights reserved License. See LICENSE for details.
# Built with dbv-specs-ops · https://github.com/davidbuenov/dbv-specs-ops
# =============================================================================

# 🧪 Testing & Validation Report

This document details the test strategy, execution, and validation results for the **EcoWeather AI Advisor** application.

---

## 1. Test Strategy Overview

To ensure the application meets both functional and non-functional requirements under the **Spec-Driven Development (SDD)** lifecycle, we implemented a dual-layered testing approach:

1. **Automated Unit Tests**: Standardized validations in Python to verify coordinate extraction, data formatting, AQI calculation bounds, and local fallback rules logic.
2. **Manual Integration Verification**: Interactive UI tests using Streamlit controls to check city searches, chart rendering, connection losses, and chatbot response behavior.

---

## 2. Automated Unit Tests

Automated unit tests are located in [tests/test_app.py](file:///c:/Users/manue/OneDrive/Documentos/Fundamentos%20de%20IA/projects/ecoweather-ai-advisor/tests/test_app.py).

### Executing Unit Tests
To run unit tests inside the local virtual environment:
```bash
.\venv\Scripts\python.exe -m unittest tests/test_app.py
```

### Test Case Descriptions
* **`test_calculate_aqi_level`**: Asserts that air quality ratings ("Excelente", "Bueno", "Moderado", "Deficiente", "Muy Deficiente") align with European Environment Agency boundaries for PM2.5 and NO₂.
* **`test_clean_weather_data_handles_empty`**: Verifies that empty/malformed API responses are handled safely and do not cause key errors or application crashes.
* **`test_clean_weather_data_with_values`**: Verifies that a valid API structure is parsed correctly into clean pandas DataFrames.
* **`test_geocoding_fallback`**: Verifies that invalid city searches fall back to Madrid, and partial name inputs (e.g., "barcel") correctly resolve to predefined coords.
* **`test_local_rules_engine`**: Validates the offline rules-based assistant's responses for the 4 critical categories: solar potential, health risks, electric vehicle battery charging, and sustainability summaries.

---

## 3. Manual Integration & Fallback Verification

### 3.1 City Search & Dynamic Geocoding
* **Procedure**: Select "Madrid" from predefined cities, then write "Valencia" in the text input box, and finally type an invalid string "Atlantis".
* **Observation**: Madrid and Valencia loaded coords and charts instantly. "Atlantis" logged a geocoding API error and safely fell back to Madrid coordinates without freezing the application interface.

### 3.2 Offline API Fallback (Downtime Simulation)
* **Procedure**: Intercept network connections or query invalid coordinates to trigger connection errors inside `app.py`.
* **Observation**: Streamlit display detected the request exception, raised a warning banner (*"⚠️ Error de conexión con Open-Meteo. Usando datos de clima locales simulados."*), and loaded mock diurnal datasets. The graphs and chatbot remained fully functional.

### 3.3 Chatbot Safety & API Key Exclusion Check
* **Procedure**: Execute without `GEMINI_API_KEY` defined.
* **Observation**: The sidebar displayed `🟡 Motor de Reglas Local (Offline)`. Asking questions like *"¿Es buen día para usar la energía solar?"* or *"Tengo asma, ¿puedo salir?"* returned instant, grammatically coherent advice matching the live dashboard statistics.
* **Procedure**: Configure `.env` with a valid `GEMINI_API_KEY` and restart the dashboard.
* **Observation**: The sidebar status turned into `🟢 Gemini Conectado`. The chatbot answered queries using the `gemini-1.5-flash` model, strictly matching the injected real-time JSON weather contexts.

---

## 4. Test Matrix & Results Summary

| Test ID | Requirement | Description | Inputs | Expected Output | Result |
|---|---|---|---|---|---|
| **T-001** | FR1 — City Selection | Test geocoding & manual search | "Madrid", "Barcelona", "Zaragoza" | Coords mapped; stats loaded | **PASSED** |
| **T-002** | FR2-FR4 — Data Fetch | Fetch forecast, radiation, air quality | Lat/Lon inputs | API JSON returned or mock loaded | **PASSED** |
| **T-003** | FR5 — Dashboard | Render interactive metrics & Plotly charts | Pandas DataFrames | Curves shown, hover actions active | **PASSED** |
| **T-004** | FR6 — AI Chatbot | Test conversational replies | User query | Context-grounded response in Spanish | **PASSED** |
| **T-005** | FR7 — Context Injection | Test RAG data inclusion | Context data | LLM parses current weather JSON | **PASSED** |
| **T-006** | FR8 — Error Handling | Simulation of network failures | Offline state | Warning banners, mock diurnal data | **PASSED** |
| **T-007** | FR9 — Security | Confirm `.env` key isolation | No hardcoded keys | `.env` git-ignored, runs successfully | **PASSED** |
