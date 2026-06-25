# =============================================================================
# EcoWeather AI Advisor — Smart Climate, Air Quality & Sustainability Assistant
# Copyright (c) 2026 Manuela Bonvie
# Licensed under the All rights reserved License. See LICENSE for details.
# Built with dbv-specs-ops · https://github.com/davidbuenov/dbv-specs-ops
# =============================================================================

# 🔌 Orígenes de Datos: Open-Meteo API

El proyecto consume datos estructurados de la API pública y abierta de **Open-Meteo** (sin restricciones de clave API para peticiones estándar), facilitando la portabilidad y robustez del proyecto en la evaluación.

---

## 🛰️ 1. Endpoints Utilizados

### 1.1 API de Geocodificación
Se utiliza para convertir el nombre textual de la ciudad seleccionada en coordenadas geográficas de latitud y longitud.
- **URL**: `https://geocoding-api.open-meteo.com/v1/search`
- **Parámetros**:
  - `name`: Nombre de la ciudad (ej: "Madrid").
  - `count`: `1` (limita al mejor resultado).
  - `language`: `es` (para recibir nombres de país/región en español).
- **Ejemplo de Respuesta JSON**:
  ```json
  {
    "results": [
      {
        "id": 3117735,
        "name": "Madrid",
        "latitude": 40.4165,
        "longitude": -3.70389,
        "country": "España"
      }
    ]
  }
  ```

### 1.2 API de Pronóstico Meteorológico (Forecast)
Proporciona el clima actual y la variación horaria y diaria de las próximas 24 horas y 7 días.
- **URL**: `https://api.open-meteo.com/v1/forecast`
- **Parámetros**:
  - `latitude` / `longitude`: Coordenadas geográficas de la ciudad.
  - `current_weather`: `true` (obtiene temperatura y viento instantáneos).
  - `hourly`: `temperature_2m,relative_humidity_2m,wind_speed_10m,direct_radiation` (para gráficos horarios).
  - `daily`: `temperature_2m_max,temperature_2m_min,shortwave_radiation_sum` (para comparar máximas/mínimas y el potencial solar acumulado).
  - `timezone`: `auto` (detecta la zona horaria local de las coordenadas).

### 1.3 API de Calidad del Aire (Air Quality)
Proporciona concentraciones de contaminantes atmosféricos y el índice de calidad del aire.
- **URL**: `https://air-quality-api.open-meteo.com/v1/air-quality`
- **Parámetros**:
  - `latitude` / `longitude`: Coordenadas de la ciudad.
  - `hourly`: `pm2_5,nitrogen_dioxide,european_aqi` (materia particulada, dióxido de nitrógeno e índice de calidad del aire europeo).
  - `timezone`: `auto`.

---

## 🛡️ 2. Estrategia de Robustez y Fallback
Si las llamadas HTTP a los endpoints de Open-Meteo fallan por problemas de red o cuotas de peticiones:
1.  **Geocodificación Local**: Se dispone de un diccionario de fallbacks estáticos para las ciudades principales:
    *   *Madrid*: `(40.4165, -3.7038)`
    *   *Barcelona*: `(41.3888, 2.1590)`
    *   *Valencia*: `(39.4698, -0.3774)`
    *   *Sevilla*: `(37.3828, -5.9732)`
    *   *Bilbao*: `(43.2627, -2.9253)`
2.  **Datos de Respaldo**: Si las APIs de forecast o calidad del aire están caídas, el sistema captura la excepción y provee una estructura de datos simulados coherente en `api_client.py` para evitar que las gráficas y KPIs de Streamlit se rompan.
