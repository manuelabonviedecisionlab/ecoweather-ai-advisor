# =============================================================================
# EcoWeather AI Advisor — Smart Climate, Air Quality & Sustainability Assistant
# Copyright (c) 2026 Manuela Bonvie
# Licensed under the All rights reserved License. See LICENSE for details.
# Built with dbv-specs-ops · https://github.com/davidbuenov/dbv-specs-ops
# =============================================================================

import os
import json
import logging
from typing import Dict, Any, List, Optional
import google.generativeai as genai
from dotenv import load_dotenv

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("EcoWeatherLLMAdvisor")

# Load environment variables
load_dotenv()

SYSTEM_PROMPT = (
    "Eres EcoWeather AI Advisor, un asistente inteligente especializado en clima, "
    "calidad del aire, radiación solar, sostenibilidad y recomendaciones energéticas. "
    "Debes responder únicamente basándote en los datos reales proporcionados por la API. "
    "Si los datos no son suficientes, indícalo claramente. No inventes información. "
    "Usa lenguaje claro, profesional y útil para usuarios no técnicos."
)

def get_api_key() -> Optional[str]:
    """Retrieves the Gemini API Key from environment variables."""
    # Ensure it's not a placeholder
    key = os.getenv("GEMINI_API_KEY")
    if not key or "your_api_key" in key or key.strip() == "":
        return None
    return key.strip()

def has_valid_llm() -> bool:
    """Checks if the Gemini API Key is configured and valid for loading."""
    return get_api_key() is not None

def generate_local_fallback_response(query: str, data: Dict[str, Any]) -> str:
    """
    Generates a high-quality rule-based response in Spanish using the real-time weather
    and environmental data in case Gemini is offline or not configured.
    """
    logger.info("Generating local rule-based fallback response.")
    
    current = data.get("current", {})
    daily = data.get("daily", {})
    hourly = data.get("hourly", {})
    city = data.get("city", "la ciudad seleccionada")
    
    temp = current.get("temperature", 20)
    humidity = current.get("humidity", 50)
    wind = current.get("wind_speed", 10)
    radiation = current.get("direct_radiation", 0)
    pm25 = current.get("pm2_5", 10)
    no2 = current.get("no2", 15)
    aqi = current.get("aqi", 30)
    
    query_lower = query.lower()
    
    # 1. Solar radiation / Solar panels query
    if any(word in query_lower for word in ["panel", "paneles", "solar", "sol", "fotovoltaica", "energía"]):
        if radiation > 150 or sum(daily.get("solar_radiation_sum", [0]))/7 > 15:
            return (
                f"**[EcoWeather Local Advisor]** Actualmente en {city} la radiación directa es de **{radiation} W/m²** "
                f"y la suma de radiación diaria media es alta. **Sí, es un buen día para usar tus paneles solares y aprovechar la energía solar.** "
                f"Las condiciones de radiación son óptimas para la generación fotovoltaica y carga de baterías."
            )
        else:
            return (
                f"**[EcoWeather Local Advisor]** La radiación solar actual es moderada/baja (**{radiation} W/m²**). "
                f"La captación con paneles solares estará limitada en este momento. Se recomienda programar los consumos "
                f"altos para los días de mayor radiación registrados en el pronóstico diario."
            )
            
    # 2. Asthma / Health query
    elif any(word in query_lower for word in ["asma", "salud", "alergia", "respirar", "pulmonar", "aire", "precaucion"]):
        status = "Bueno"
        action = "Puedes realizar actividades al aire libre con normalidad."
        if aqi > 50 or pm25 > 15 or no2 > 40:
            status = "Moderado / Desfavorable"
            action = ("Se aconseja que las personas con problemas respiratorios o asma limiten "
                      "las actividades al aire libre de alta intensidad, mantengan las ventanas cerradas en "
                      "las horas pico de tráfico y lleven su medicación de rescate.")
        elif aqi > 100 or pm25 > 25:
            status = "Dañino / Muy Desfavorable"
            action = ("Riesgo elevado. Personas sensibles y con asma deben permanecer en interiores. "
                      "Se recomienda el uso de mascarilla en exteriores y purificadores de aire en el hogar.")
                      
        return (
            f"**[EcoWeather Local Advisor]** Análisis de salud para {city}:\n"
            f"- **PM2.5**: {pm25} µg/m³\n"
            f"- **NO2**: {no2} µg/m³\n"
            f"- **AQI**: {aqi} ({status})\n\n"
            f"**Recomendación**: {action}"
        )
        
    # 3. EV Charging query
    elif any(word in query_lower for word in ["vehículo", "vehiculo", "coche", "eléctrico", "electrico", "cargar", "batería", "bateria"]):
        # Find day with maximum shortwave radiation for solar charging
        daily_times = daily.get("time", [])
        solar_sums = daily.get("solar_radiation_sum", [])
        
        if len(daily_times) > 0 and len(solar_sums) > 0:
            max_sol_idx = solar_sums.index(max(solar_sums))
            best_day = daily_times[max_sol_idx]
            max_rad = solar_sums[max_sol_idx]
            return (
                f"**[EcoWeather Local Advisor]** Para cargar tu vehículo eléctrico maximizando el uso de energía limpia, "
                f"el mejor día de la semana en {city} será el **{best_day}** con una radiación solar diaria de **{max_rad} MJ/m²**. "
                f"Hoy contamos con una radiación de **{radiation} W/m²**. Si cargas hoy, procura hacerlo en las horas centrales (11:00 - 15:00)."
            )
        else:
            return (
                f"**[EcoWeather Local Advisor]** Actualmente en {city} la radiación solar directa es de **{radiation} W/m²**. "
                f"Se recomienda realizar la carga en las horas centrales del día para aprovechar la posible microgeneración "
                f"o utilizar tarifas nocturnas si la radiación solar del periodo no es suficiente."
            )
            
    # 4. Climate risks
    elif any(word in query_lower for word in ["riesgo", "riesgos", "alerta", "peligro", "extremo"]):
        risks = []
        if temp > 35:
            risks.append(f"Temperatura extremadamente alta ({temp}°C) - Riesgo de golpe de calor.")
        elif temp < 3:
            risks.append(f"Temperaturas muy bajas ({temp}°C) - Riesgo de heladas.")
        if wind > 40:
            risks.append(f"Viento fuerte ({wind} km/h) - Alerta por ráfagas.")
        if aqi > 50:
            risks.append(f"Calidad del aire desfavorable (AQI: {aqi}).")
            
        if not risks:
            return f"**[EcoWeather Local Advisor]** No se detectan riesgos climáticos extremos ni alertas para esta semana en {city}. El clima se mantiene en rangos seguros."
        else:
            return f"**[EcoWeather Local Advisor]** Se detectan los siguientes riesgos climáticos en {city}:\n" + "\n".join([f"- {r}" for r in risks])

    # 5. Executive Summary / General
    else:
        max_temps = daily.get("temp_max", [])
        min_temps = daily.get("temp_min", [])
        week_max = max(max_temps) if max_temps else temp
        week_min = min(min_temps) if min_temps else temp
        
        return (
            f"**[EcoWeather Local Advisor]** Resumen Ejecutivo para {city}:\n"
            f"- **Temperatura actual**: {temp}°C (Rango semanal: {week_min}°C a {week_max}°C).\n"
            f"- **Viento / Humedad**: {wind} km/h | {humidity}%.\n"
            f"- **Calidad del Aire**: AQI de {aqi} (PM2.5: {pm25} µg/m³, NO2: {no2} µg/m³).\n"
            f"- **Potencial Solar**: Radiación de {radiation} W/m².\n\n"
            f"La atmósfera está estable. Te sugiero consultar las pestañas del dashboard para un desglose por horas de cada variable."
        )

def get_ai_recommendation(query: str, weather_data: Dict[str, Any]) -> str:
    """
    Assembles context, validates API configuration, calls Gemini API or runs the local fallback.
    """
    api_key = get_api_key()
    
    if not api_key:
        logger.warning("Gemini API key is not configured. Running fallback engine.")
        return generate_local_fallback_response(query, weather_data)
        
    try:
        # Prepare context data
        context = {
            "ciudad": weather_data.get("city"),
            "pais": weather_data.get("country"),
            "coordenadas": {
                "latitud": weather_data.get("latitude"),
                "longitud": weather_data.get("longitude")
            },
            "tiempo_actual": weather_data.get("current"),
            "pronostico_semanal_diario": weather_data.get("daily"),
            "calidad_aire_actual": {
                "pm2_5": weather_data.get("current", {}).get("pm2_5"),
                "no2": weather_data.get("current", {}).get("no2"),
                "aqi": weather_data.get("current", {}).get("aqi")
            }
        }
        
        # Configure Gemini Client
        genai.configure(api_key=api_key)
        
        # Prepare Prompt
        prompt = (
            f"DATOS DE LA API EN TIEMPO REAL (CONTEXTO):\n"
            f"{json.dumps(context, indent=2)}\n\n"
            f"PREGUNTA DEL USUARIO:\n"
            f"{query}\n\n"
            f"Instrucción: Responde en español de forma profesional, clara y concisa utilizando ÚNICAMENTE "
            f"los datos de clima, calidad del aire y radiación solar proporcionados arriba en el contexto. "
            f"Si los datos no contienen la información para responder la pregunta, indícalo explícitamente "
            f"sin inventar nada."
        )
        
        # Call model
        model = genai.GenerativeModel(
            model_name="gemini-1.5-flash",
            system_instruction=SYSTEM_PROMPT
        )
        
        logger.info("Calling Gemini API...")
        response = model.generate_content(prompt)
        
        if response and response.text:
            return response.text.strip()
        else:
            logger.error("Empty response received from Gemini API. Falling back.")
            return generate_local_fallback_response(query, weather_data)
            
    except Exception as e:
        logger.error(f"Error calling Gemini API: {e}. Falling back to local rules.")
        return generate_local_fallback_response(query, weather_data)
