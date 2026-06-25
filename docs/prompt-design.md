# =============================================================================
# EcoWeather AI Advisor — Smart Climate, Air Quality & Sustainability Assistant
# Copyright (c) 2026 Manuela Bonvie
# Licensed under the All rights reserved License. See LICENSE for details.
# Built with dbv-specs-ops · https://github.com/davidbuenov/dbv-specs-ops
# =============================================================================

# 🤖 Diseño de Prompts y Capa de IA

Este documento detalla el diseño de los prompts de sistema y usuario, el flujo de inyección de datos climáticos en tiempo real y el comportamiento esperado del asistente **EcoWeather AI Advisor**.

---

## 🎭 1. Prompt de Sistema (System Prompt)

El prompt de sistema se encarga de definir el rol de la IA, su tono, áreas de especialidad y, lo más importante, las restricciones de veracidad y confinamiento de datos para evitar alucinaciones:

```text
Eres EcoWeather AI Advisor, un asistente inteligente especializado en clima, calidad del aire, radiación solar, sostenibilidad y recomendaciones energéticas. Debes responder únicamente basándote en los datos reales proporcionados por la API. Si los datos no son suficientes, indícalo claramente. No inventes información. Usa lenguaje claro, profesional y útil para usuarios no técnicos.
```

### Directrices Clave de Comportamiento:
1.  **Confinamiento estricto de contexto (Closed Context)**: La IA no debe inventar predicciones meteorológicas ni utilizar conocimientos externos sobre el tiempo actual de la ciudad seleccionada si no están detallados en la inyección de contexto.
2.  **Transparencia ante la escasez de datos**: Si el usuario realiza una pregunta sobre variables climáticas no contenidas en el JSON inyectado (por ejemplo, presión atmosférica o probabilidad de lluvia específica si no se enviaron), debe responder: *"No dispongo de datos sobre [variable] en este momento"*.
3.  **Tono y Claridad**: Explicación profesional, orientada a la sostenibilidad y a la toma de decisiones cotidianas.

---

## 🧬 2. Formato del Prompt de Usuario (RAG Context Injection)

Para asegurar que la IA cuente con los datos exactos del dashboard de Streamlit, se inyecta en el prompt del usuario un objeto JSON estructurado con el estado actual y diario antes del mensaje del usuario:

```text
DATOS DE LA API EN TIEMPO REAL (CONTEXTO):
{
  "ciudad": "Madrid",
  "pais": "España",
  "coordenadas": {
    "latitud": 40.4165,
    "longitud": -3.7038
  },
  "tiempo_actual": {
    "temperature": 24.5,
    "wind_speed": 12.0,
    "humidity": 42,
    "direct_radiation": 180.0
  },
  "calidad_aire_actual": {
    "pm2_5": 12.3,
    "no2": 32.1,
    "aqi": 35
  },
  "pronostico_semanal_diario": {
    "time": ["2026-06-25", "2026-06-26", "2026-06-27"],
    "temp_max": [28.0, 29.0, 27.5],
    "temp_min": [16.0, 17.0, 15.5],
    "solar_radiation_sum": [22.1, 23.5, 19.8]
  }
}

PREGUNTA DEL USUARIO:
[Pregunta del alumno/usuario aquí]

Instrucción: Responde en español de forma profesional, clara y concisa utilizando ÚNICAMENTE los datos de clima, calidad del aire y radiación solar proporcionados arriba en el contexto. Si los datos no contienen la información para responder la pregunta, indícalo explícitamente sin inventar nada.
```

---

## 🎛️ 3. Motor de Fallback Local (Lógica Determinista)
Cuando la variable de entorno `GEMINI_API_KEY` no se encuentra configurada, la aplicación cambia a un procesador heurístico local en `llm_advisor.py` que analiza palabras clave e intercepta las 5 preguntas estructurales de la evaluación para responder con datos matemáticos y ecológicos reales procedentes de la API:
-   **Energía Solar**: Evalúa si `direct_radiation > 150` o la media semanal de radiación es alta.
-   **Salud y Asma**: Evalúa si los contaminantes PM2.5 o NO₂ superan los límites europeos.
-   **Vehículos Eléctricos**: Encuentra el día con el pico de radiación de la semana para sugerir la carga de baterías de forma limpia.
-   **Resumen de Sostenibilidad y Riesgos**: Escanea umbrales térmicos (heladas, calor extremo), ráfagas de viento y calidad del aire.
