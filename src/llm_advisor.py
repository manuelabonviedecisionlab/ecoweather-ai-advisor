# =============================================================================
# EcoWeather AI Advisor — Smart Climate, Air Quality & Sustainability Assistant
# Copyright (c) 2026 Manuela Bonvie
# Licensed under the All rights reserved License. See LICENSE for details.
# Built with dbv-specs-ops · https://github.com/davidbuenov/dbv-specs-ops
# =============================================================================

import os
import logging
from typing import Dict, Any, Optional
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables
load_dotenv()

logger = logging.getLogger("EcoWeatherLLMAdvisor")

SYSTEM_INSTRUCTION = (
    "Eres EcoWeather AI Advisor, un asistente inteligente especializado en clima, calidad del aire, "
    "radiación solar, sostenibilidad y recomendaciones energéticas. Debes responder únicamente "
    "basándote en los datos reales proporcionados por la API en el contexto. Si los datos no son "
    "suficientes para responder la pregunta, indícalo claramente. No inventes valores. Usa "
    "lenguaje claro, profesional y útil para usuarios no técnicos. Responde siempre en español."
)

def get_gemini_api_key() -> Optional[str]:
    """
    Securely retrieves the Gemini API key from environment variables.
    Returns None if key is missing or set to the default placeholder.
    """
    key = os.getenv("GEMINI_API_KEY")
    if not key or key.strip() == "" or "your_api_key_here" in key:
        return None
    return key.strip()

def run_local_rules_engine(query: str, context: Dict[str, Any]) -> str:
    """
    Local heuristic rules engine to answer standard climate, air quality, solar
    and EV queries when Gemini API is unavailable.
    """
    q_lower = query.lower()
    # Simple accent normalization to match ASCII keywords
    replacements = {
        "á": "a", "é": "e", "í": "i", "ó": "o", "ú": "u",
        "ü": "u", "ñ": "n"
    }
    for accent, clean in replacements.items():
        q_lower = q_lower.replace(accent, clean)
        
    city = context.get("ciudad", "la ciudad seleccionada")
    
    # Extract current parameters
    weather_current = context.get("tiempo_actual", {})
    temp = weather_current.get("temperature", 15.0)
    wind = weather_current.get("wind_speed", 10.0)
    humidity = weather_current.get("humidity", 50)
    direct_rad = weather_current.get("direct_radiation", 0.0)
    
    # Extract air quality parameters
    aqi_current = context.get("calidad_aire_actual", {})
    pm25 = aqi_current.get("pm2_5", 5.0)
    no2 = aqi_current.get("no2", 15.0)
    aqi_str = aqi_current.get("aqi_level", "Bueno")
    
    # Extract weekly forecast daily lists
    daily = context.get("pronostico_semanal_diario", {})
    daily_times = daily.get("time", [])
    daily_temp_max = daily.get("temp_max", [])
    daily_temp_min = daily.get("temp_min", [])
    daily_rad_sum = daily.get("solar_radiation_sum", [])
    
    # Identify best solar day of the week
    best_solar_day = "N/A"
    max_rad_val = 0.0
    if daily_rad_sum and daily_times:
        try:
            max_idx = daily_rad_sum.index(max(daily_rad_sum))
            best_solar_day = daily_times[max_idx]
            max_rad_val = daily_rad_sum[max_idx]
        except Exception:
            pass

    # 1. SOLAR / ENERGY POTENTIAL
    if any(k in q_lower for k in ["solar", "energia", "sol", "panel", "electricidad"]):
        response = (
            f"☀️ **Análisis de Potencial Solar (Asesor Local Offline) para {city}:**\n\n"
            f"- **Potencial Actual:** La radiación solar directa instantánea es de **{direct_rad:.1f} W/m²**. "
        )
        if direct_rad > 150:
            response += "Este nivel es **Óptimo** para generación fotovoltaica o sistemas térmicos en tiempo real.\n"
        else:
            response += "El nivel es **Bajo**, adecuado para cargas pasivas o mantenimiento de baterías.\n"
            
        if best_solar_day != "N/A":
            response += (
                f"- **Mejor Día de la Semana:** Se proyecta que el **{best_solar_day}** sea el día con mayor "
                f"acumulado solar térmico, alcanzando **{max_rad_val:.1f} MJ/m²**. Es una fecha recomendada para "
                f"maximizar el autoconsumo solar en lavados, calefacción o carga de acumuladores."
            )
        return response

    # 2. AIR QUALITY / HEALTH / ASTHMA / RESPIRATION
    if any(k in q_lower for k in ["salud", "asma", "respirar", "alergia", "pulmon", "aire", "calidad"]):
        response = (
            f"🫁 **Informe de Salud Respiratoria y Calidad del Aire (Asesor Local Offline) para {city}:**\n\n"
            f"- **Estado General:** La calidad del aire actual está catalogada como **{aqi_str}**.\n"
            f"- **Métricas Clave:** PM2.5 = **{pm25:.1f} µg/m³** | NO₂ = **{no2:.1f} µg/m³**.\n\n"
            f"**Recomendaciones:**\n"
        )
        if aqi_str in ["Excelente", "Bueno"]:
            response += "✅ Las condiciones del aire son óptimas. Actividades al aire libre y ventilación de interiores son totalmente seguras."
        elif aqi_str == "Moderado":
            response += "⚠️ Calidad de aire aceptable. Personas con alta sensibilidad respiratoria (asma, EPOC, alergia grave) deben vigilar la aparición de síntomas ligeros al realizar esfuerzos prolongados en el exterior."
        else:
            response += "🚨 **Alerta de Contaminación:** Se desaconsejan actividades al aire libre prolongadas para grupos vulnerables (niños, ancianos, asmáticos). Mantenga las ventanas cerradas y utilice purificadores de aire si dispone de ellos."
        return response

    # 3. ELECTRIC VEHICLES / BATTERY CHARGING
    if any(k in q_lower for k in ["vehiculo", "coche", "cargar", "bateria", "electrico", "enchufe"]):
        if best_solar_day != "N/A":
            return (
                f"⚡ **Planificación de Carga de Vehículo Eléctrico (Asesor Local Offline) para {city}:**\n\n"
                f"- **Recomendación Principal:** El día óptimo para recargar tu vehículo eléctrico con energía solar limpia "
                f"será el **{best_solar_day}**, dado que presenta el pico de radiación acumulada semanal de **{max_rad_val:.1f} MJ/m²**.\n"
                f"- **Consejo Horario:** Carga preferiblemente entre las **11:00 y las 15:00**, ventana de máxima producción "
                f"en la que la radiación directa actual es de **{direct_rad:.1f} W/m²**. Esto maximiza la tasa de energía "
                f"solar directa inyectada."
            )
        else:
            return (
                f"⚡ **Planificación de Carga (Asesor Local Offline) para {city}:**\n\n"
                f"Actualmente la radiación directa es de **{direct_rad:.1f} W/m²**. Programe las cargas en las horas centrales "
                f"del día para aprovechar la luz solar disponible."
            )

    # 4. SUSTAINABILITY / WEATHER RISKS SUMMARY
    if any(k in q_lower for k in ["resumen", "sostenibilidad", "riesgo", "alerta", "tiempo", "clima", "pronostico"]):
        risks = []
        if temp > 35:
            risks.append("🚨 Calor extremo (riesgo de golpe de calor e incendios).")
        elif temp < 5:
            risks.append("🚨 Temperaturas muy bajas (riesgo de heladas).")
        if wind > 30:
            risks.append(f"🚨 Viento fuerte ({wind:.1f} km/h).")
        if aqi_str not in ["Excelente", "Bueno"]:
            risks.append(f"🚨 Calidad del aire degradada ({aqi_str}).")
            
        risks_str = "\n".join(risks) if risks else "✅ No se detectan alertas climáticas extremas o riesgos ambientales graves."
        
        return (
            f"🌿 **Resumen Climático y Alertas Ecológicas para {city}:**\n\n"
            f"- **Temperatura actual:** {temp:.1f}°C\n"
            f"- **Viento:** {wind:.1f} km/h | **Humedad:** {humidity}%\n"
            f"- **Calidad del Aire:** {aqi_str} (PM2.5: {pm25:.1f} µg/m³)\n"
            f"- **Radiación Solar:** {direct_rad:.1f} W/m²\n\n"
            f"**Alertas Activas:**\n{risks_str}\n\n"
            f"*Nota: Este resumen se genera localmente mediante el motor de reglas offline.*"
        )

    # 5. DEFAULT INTERACTION
    return (
        f"👋 ¡Hola! Soy **EcoWeather AI Advisor** (Asistente Local).\n\n"
        f"En **{city}** la temperatura actual es de **{temp:.1f}°C** y la calidad del aire es **{aqi_str}**.\n\n"
        f"Como asesor de sostenibilidad local, puedo informarte detalladamente sobre:\n"
        f"- ☀️ **Potencial Solar** y uso de paneles fotovoltaicos.\n"
        f"- 🫁 **Recomendaciones de Salud** relacionadas con alergias, asma o contaminación.\n"
        f"- ⚡ El mejor día de la semana para **cargar tu vehículo eléctrico**.\n"
        f"- 🌿 Un **resumen ecológico** y de riesgos generales para el día de hoy.\n\n"
        f"¿En cuál de estos aspectos te gustaría que profundizáramos?"
    )

def generate_advisor_response(query: str, context_data: Dict[str, Any]) -> str:
    """
    Generates the climate, air quality and energy recommendations by combining live API
    metrics with Gemini LLM. If Gemini API key is not configured or fails, it falls back
    to the qualitative local rules engine.
    """
    api_key = get_gemini_api_key()
    
    if not api_key:
        logger.info("Gemini API key is not configured. Falling back to Local Rules Engine.")
        return run_local_rules_engine(query, context_data)
        
    try:
        genai.configure(api_key=api_key)
        
        # Structure the prompt
        user_prompt = (
            f"DATOS DE LA API EN TIEMPO REAL (CONTEXTO):\n"
            f"{context_data}\n\n"
            f"PREGUNTA DEL USUARIO:\n"
            f"{query}\n\n"
            f"Instrucción: Responde en español de forma profesional, clara y concisa utilizando "
            f"ÚNICAMENTE los datos de clima, calidad del aire y radiación solar proporcionados arriba "
            f"en el contexto. Si los datos no contienen la información para responder la pregunta, "
            f"indícalo explícitamente sin inventar nada."
        )
        
        # Call the Gemini model
        model = genai.GenerativeModel(
            model_name="gemini-1.5-flash",
            system_instruction=SYSTEM_INSTRUCTION
        )
        
        response = model.generate_content(user_prompt)
        return response.text
        
    except Exception as e:
        logger.error(f"Error calling Gemini API: {e}. Falling back to Local Rules Engine.")
        return run_local_rules_engine(query, context_data)

