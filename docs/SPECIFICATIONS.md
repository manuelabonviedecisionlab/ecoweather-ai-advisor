# =============================================================================
# EcoWeather AI Advisor — Smart Climate, Air Quality & Sustainability Assistant
# Copyright (c) 2026 Manuela Bonvie
# Licensed under the All rights reserved License. See LICENSE for details.
# Built with dbv-specs-ops · https://github.com/davidbuenov/dbv-specs-ops
# =============================================================================

# SPECIFICATIONS.md

# EcoWeather AI Advisor

## 1. Project Overview

**EcoWeather AI Advisor** is a Streamlit-based intelligent dashboard that combines real-time weather, air quality and solar radiation data from the Open-Meteo API with a conversational AI assistant powered by a Large Language Model.

The application helps users understand weather conditions, air quality risks, solar energy opportunities and sustainability recommendations for a selected city.

## 2. Problem Statement

Climate, air quality and energy-related data are often available but difficult for non-technical users to interpret. Users may need practical answers such as:

* Is today a good day to use solar energy?
* Should a person with respiratory sensitivity take precautions?
* What is the sustainability outlook for this week?
* Which days show higher solar radiation?

The project transforms raw environmental data into clear visual insights and AI-generated recommendations.

## 3. Target Users

* General users interested in weather and air quality.
* Citizens concerned about sustainability.
* People who want practical climate and health recommendations.
* Business or operations users who need quick environmental summaries.
* Students learning how AI can combine APIs, dashboards and LLMs.

## 4. Main Objectives

* Consume real data from a public API.
* Display climate, air quality and solar radiation indicators in a dashboard.
* Integrate an AI chatbot that answers based on the API data.
* Avoid hallucinations by injecting real API context into the prompt.
* Use Spec-Driven Development methodology.
* Keep the repository clean, documented and secure.

## 5. Functional Requirements

### FR1 — City Selection

The user must be able to select or enter a city.

### FR2 — Weather Data

The app must retrieve weather forecast data from Open-Meteo.

### FR3 — Air Quality Data

The app must retrieve air quality indicators such as PM2.5 and NO2 when available.

### FR4 — Solar Radiation Data

The app must retrieve solar radiation indicators useful for energy recommendations.

### FR5 — Dashboard

The app must display KPIs and charts for temperature, wind, air quality and solar radiation.

### FR6 — AI Chatbot

The app must include a chatbot that answers user questions using the data returned by the API.

### FR7 — Context Injection

The app must send structured API data to the LLM as context.

### FR8 — Error Handling

If the API fails, the app must show a friendly error message.

### FR9 — Security

The app must manage LLM API keys through environment variables and never expose them in GitHub.

## 6. Non-Functional Requirements

* The interface must be simple and clear.
* The app must be easy to run locally.
* The code must be organized in modules.
* The documentation must explain installation, configuration and execution.
* API failures must be handled gracefully.
* The assistant must avoid unsupported claims.

## 7. Public API

The application consumes data from the public and open **Open-Meteo API** (which requires no API key for standard queries).

### 7.1 Geocoding API
- **Endpoint URL**: `https://geocoding-api.open-meteo.com/v1/search`
- **Query Parameters**:
  - `name` (string): Target city name.
  - `count` (integer): Limiting factor set to `1` (best match).
  - `language` (string): Set to `es` (Spanish names/regions).

### 7.2 Weather Forecast API
- **Endpoint URL**: `https://api.open-meteo.com/v1/forecast`
- **Query Parameters**:
  - `latitude` / `longitude` (float): City coordinates.
  - `current_weather` (boolean): Set to `true` to fetch instant temperature and wind.
  - `hourly` (comma-separated): `temperature_2m,relative_humidity_2m,wind_speed_10m,direct_radiation`.
  - `daily` (comma-separated): `temperature_2m_max,temperature_2m_min,shortwave_radiation_sum`.
  - `timezone` (string): Set to `auto`.

### 7.3 Air Quality API
- **Endpoint URL**: `https://air-quality-api.open-meteo.com/v1/air-quality`
- **Query Parameters**:
  - `latitude` / `longitude` (float): City coordinates.
  - `hourly` (comma-separated): `pm2_5,nitrogen_dioxide,european_aqi`.
  - `timezone` (string): Set to `auto`.

### Expected Data Fields
- Current Temperature (°C), Current Wind Speed (km/h) and Current Direct Radiation (W/m²).
- Hourly relative humidity (%) and direct solar radiation curves.
- Daily temperature extremes (max/min) and solar radiation sum (MJ/m²).
- PM2.5 and Nitrogen Dioxide (NO₂) concentrations (µg/m³) and European AQI values.

## 8. LLM Provider

The selected LLM provider is Gemini API.

The API key must be configured in a local `.env` file:

```text
GEMINI_API_KEY=your_api_key_here
```

The `.env` file must never be uploaded to GitHub.

## 9. Prompt Design

The AI assistant must follow this system instruction:

“You are EcoWeather AI Advisor, an intelligent assistant specialized in weather, air quality, solar radiation, sustainability and energy recommendations. You must answer only using the real data provided by the API. If the available data is insufficient, say so clearly. Do not invent values. Use clear, professional and useful language for non-technical users.”

## 10. User Flow

1. User opens the Streamlit app.
2. User selects a city.
3. The app retrieves weather and air quality data from Open-Meteo.
4. The dashboard displays KPIs and charts.
5. The user asks a question in the chatbot.
6. The app injects the API data into the LLM prompt.
7. The AI assistant provides a recommendation based on the data.

## 10.5. Use Cases

### UC1 — Real-time Weather & Solar Potential Dashboard
- **Actor**: General User / Household Owner
- **Preconditions**: Selects a valid Spanish city or searches for one.
- **Flow**:
  1. User views dashboard KPIs for temperature, wind, humidity, and direct radiation.
  2. User views interactive Plotly curves indicating temperature variations and direct solar radiation forecasts for the next 72 hours.
- **Expected Outcome**: Instant visibility into the local environmental state.

### UC2 — Air Quality & Respiratory Protection Alerts
- **Actor**: Vulnerable User / Asthmatic Citizen
- **Preconditions**: Visualizes the Air Quality tab.
- **Flow**:
  1. The application calculates the qualitative European AQI based on current PM2.5 and NO₂.
  2. The dashboard updates and shows color-coded health warning banners with custom medical recommendations.
- **Expected Outcome**: Health precautions tailored directly to local particulate pollution.

### UC3 — Photovoltaic & Energy Self-Consumption Advisory
- **Actor**: Eco-Conscious Citizen
- **Preconditions**: Enters tab 3 and selects "☀️ ¿Es hoy buen día para usar la energía solar?".
- **Flow**:
  1. Chatbot receives direct radiation and daily radiation context.
  2. Assistant answers in Spanish indicating if conditions are optimal and gives energy-saving advice.
- **Expected Outcome**: Grounded photovoltaic planning.

### UC4 — Electric Vehicle Smart Charging Schedule
- **Actor**: Electric Vehicle Driver
- **Preconditions**: Enters tab 3 and selects "⚡ ¿Cuándo me conviene cargar la batería de mi coche eléctrico?".
- **Flow**:
  1. Chatbot identifies the peak solar radiation day of the week.
  2. Assistant recommends charging on that specific date between 11:00 and 15:00.
- **Expected Outcome**: Optimization of EV battery charging using clean solar power.

### UC5 — Weekly Sustainability Summary & Climatic Risks
- **Actor**: Student / Sustainability Analyst
- **Preconditions**: Selects the general summary prompt or submits custom queries.
- **Flow**:
  1. The app compiles temperature extremes, relative humidity peaks, wind gusts, and AQI indexes.
  2. The LLM (or rules engine) delivers a structured weekly ecological audit in Spanish.
- **Expected Outcome**: Summary of environmental alerts and weather risks.

## 11. Architecture

app.py
Main Streamlit interface.

src/api_client.py
Handles Open-Meteo API requests.

src/charts.py
Creates Plotly visualizations.

src/llm_advisor.py
Handles Gemini API integration and prompt construction.

src/utils.py
Utility functions for formatting, validation and error handling.

docs/
Project documentation and specifications.

## 12. Error Handling

The application must handle:

* Invalid city.
* API connection failure.
* Missing data.
* Missing Gemini API key.
* LLM response failure.

User-friendly messages must be displayed instead of technical errors.

## 13. Security Requirements

* API keys must be stored in `.env`.
* `.env` must be included in `.gitignore`.
* `.env.example` must be provided without real keys.
* No secrets must be committed to GitHub.

## 14. Evaluation Evidence

The project will provide:

* Functional Streamlit app.
* GitHub repository.
* README.md.
* docs/SPECIFICATIONS.md.
* task.md.
* memory.md.
* walkthrough.md.
* Demo video of maximum 3 minutes.

## 15. Future Improvements

* Add more cities.
* Add geolocation.
* Add downloadable reports.
* Add historical comparison.
* Add Function Calling.
* Add energy cost estimation.
* Add multilingual assistant.
