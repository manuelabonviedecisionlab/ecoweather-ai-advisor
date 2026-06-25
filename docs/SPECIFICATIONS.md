# =============================================================================
# EcoWeather AI Advisor — Smart Climate, Air Quality & Sustainability Assistant
# Copyright (c) 2026 Manuela Bonvie
# Licensed under the All rights reserved License. See LICENSE for details.
# Built with dbv-specs-ops · https://github.com/davidbuenov/dbv-specs-ops
# =============================================================================

# 📋 Especificaciones Técnicas: EcoWeather AI Advisor

**Smart Climate, Air Quality & Sustainability Assistant**

---

## 🎯 1. Objetivo del Producto
El **EcoWeather AI Advisor** es una herramienta digital de evaluación académica para el módulo de Fundamentos de Inteligencia Artificial. Su meta es consolidar un panel interactivo (dashboard) y un asistente conversacional inteligente (chatbot) que combine datos reales obtenidos de una API pública meteorológica y de calidad del aire con las capacidades de razonamiento de un Modelo de Lenguaje de Gran Escala (LLM). La IA procesará la información meteorológica estructurada para aconsejar al usuario en aspectos energéticos, de salud personal y de sostenibilidad ambiental en general.

---

## 👥 2. Usuarios Objetivo
- **Evaluadores académicos y profesores**: Que buscan calificar el uso correcto de arquitecturas limpias, conexiones a APIs robustas, integraciones de IA seguras, buenas prácticas de desarrollo (SDD) y diseño de prompts.
- **Usuarios domésticos e interesados en sostenibilidad**: Ciudadanos que quieren tomar decisiones diarias basadas en datos de clima, calidad del aire y radiación solar (por ejemplo, personas asmáticas que vigilan el nivel de PM2.5, propietarios de paneles solares, conductores de vehículos eléctricos, etc.).

---

## ✨ 3. Requisitos Funcionales

### A. Barra Lateral (Sidebar) de Configuración
- **Selector de Ciudad**: Menú desplegable para seleccionar ciudades de España (Madrid, Barcelona, Valencia, Sevilla, Bilbao).
- **Selector de País**: Bloqueado en "España" de manera visual.
- **Selector de Tipo de Análisis**: Opción de cambiar de vista o foco temático:
  - Clima
  - Calidad del Aire
  - Radiación Solar
  - Recomendación Energética
  - Recomendación de Salud
  - Resumen Ejecutivo

### B. Dashboard Visual y KPIs
Presentación interactiva de las siguientes métricas clave en la sección superior del panel principal:
- Temperatura actual (°C).
- Temperatura máxima de la semana (°C).
- Temperatura mínima de la semana (°C).
- Velocidad del viento (km/h).
- Humedad relativa (%).
- Radiación solar máxima registrada ($W/m^2$).
- Concentración de Material Particulado Fino (PM2.5 en $\mu g/m^3$).
- Dióxido de Nitrógeno (NO2 en $\mu g/m^3$).
- Índice de Calidad del Aire (ICA) clasificado cualitativamente según la normativa europea.

### C. Visualización de Gráficos Interactivos
Construcción de gráficos interactivos utilizando la librería **Plotly**:
1. **Temperatura por Horas**: Tendencia de temperatura durante las últimas 24 horas y previsión para los próximos días.
2. **Calidad del Aire (PM2.5 / NO2)**: Comparativa temporal de contaminantes por horas.
3. **Radiación Solar**: Distribución horaria para identificar picos de generación fotovoltaica.
4. **Viento**: Historial y previsión de velocidad de ráfagas.
5. **Comparación Semanal**: Tendencia de temperaturas máximas y mínimas de los próximos 7 días.

### D. Chatbot IA Integrado
- Interfaz de chat nativa de Streamlit (`st.chat_input` y `st.chat_message`).
- Historial de conversación activo en la sesión.
- Procesamiento del contexto estructurado: Inyección de datos climáticos actuales y semanales en formato JSON como parte del prompt del chatbot.
- **Asistente Fiel a los Datos**: Restricción rigurosa mediante prompt de sistema para que la IA responda únicamente con base en el contexto inyectado de la API de Open-Meteo.
- **Fallback Resiliente**: Si no existe clave API de Gemini (`GEMINI_API_KEY`), el chatbot se degrada a un motor local basado en reglas simples que responde preguntas predefinidas sin tumbar la aplicación.

---

## ⚙️ 4. Requisitos No Funcionales
- **Lenguaje**: Interfaz de usuario en español.
- **Seguridad**: La clave de la API de Gemini debe cargarse únicamente a través de la variable de entorno `GEMINI_API_KEY` utilizando un archivo `.env`. El archivo `.env` debe estar estrictamente ignorado en `.gitignore`.
- **Rendimiento**: Carga rápida de la UI usando la caché de Streamlit (`st.cache_data` o `st.cache_resource`) para evitar llamadas recurrentes innecesarias a las APIs en cada recarga de pantalla.
- **Estética**: Diseño minimalista, elegante, con colores suaves representativos del medio ambiente (verde oliva, azul cielo, gris pizarra) y tipografías claras.
- **Robustez**: Manejo preventivo de excepciones ante errores de red de Open-Meteo o de autenticación de Gemini API.

---

## 🔌 5. APIs y Endpoints Utilizados
Consumo directo del servicio público **Open-Meteo API** (libre de claves API para peticiones generales):

1. **Geocoding API**: 
   - URL: `https://geocoding-api.open-meteo.com/v1/search`
   - Parámetros: `name` (nombre de la ciudad), `count=1`, `language=es`
2. **Forecast Weather API**:
   - URL: `https://api.open-meteo.com/v1/forecast`
   - Parámetros: `latitude`, `longitude`, `current_weather=true`, `hourly=temperature_2m,relative_humidity_2m,wind_speed_10m,direct_radiation`, `daily=temperature_2m_max,temperature_2m_min,shortwave_radiation_sum`, `timezone=auto`
3. **Air Quality API**:
   - URL: `https://air-quality-api.open-meteo.com/v1/air-quality`
   - Parámetros: `latitude`, `longitude`, `hourly=pm2_5,nitrogen_dioxide,european_aqi`, `timezone=auto`

---

## 🤖 6. Modelo LLM y Diseño de Prompts

- **LLM Elegido**: Google Gemini (modelo `gemini-1.5-flash` por su balance óptimo de velocidad, capacidad de contexto y bajo coste).
- **Prompt de Sistema**:
  > Eres EcoWeather AI Advisor, un asistente inteligente especializado en clima, calidad del aire, radiación solar, sostenibilidad y recomendaciones energéticas. Debes responder únicamente basándote en los datos reales proporcionados por la API. Si los datos no son suficientes, indícalo claramente. No inventes información. Usa lenguaje claro, profesional y útil para usuarios no técnicos.
- **Diseño del Contexto Inyectado**:
  El prompt del usuario se acompaña del estado actual del clima formateado como JSON para el LLM:
  ```json
  {
    "ciudad": "Madrid",
    "fecha_analisis": "2026-06-25",
    "clima_actual": {
      "temperatura": 24.5,
      "humedad": 42,
      "viento": 12.0
    },
    "pronostico_semanal": { ... },
    "calidad_aire": {
      "pm2_5": 12.3,
      "no2": 32.1,
      "ica_europeo": 35
    }
  }
  ```

---

## 🏗️ 7. Arquitectura del Software
Arquitectura modular desacoplada en tres capas:
1. **Capa de Datos (`src/api_client.py`)**: Clase o conjunto de funciones para consumir, filtrar, limpiar y formatear las respuestas HTTP de Open-Meteo.
2. **Capa de Inteligencia (`src/llm_advisor.py`)**: Controlador encargado del ciclo de vida de la conexión con Gemini y la ejecución del motor de fallbacks local.
3. **Capa de Presentación (`app.py`)**: Interfaz web construida con Streamlit que maneja el ciclo de dibujado de los widgets, visualización con Plotly e interacción del chat.

```mermaid
graph TD
    A[app.py Streamlit UI] --> B[src/api_client.py Open-Meteo Client]
    A --> C[src/llm_advisor.py Gemini Advisor]
    B -->|Llamadas HTTP| D[Open-Meteo API]
    C -->|API Key .env| E[Google Gemini LLM]
    C -.->|Fallback si no hay API Key| F[Motor Reglas Local]
```

---

## 🚦 8. Flujo de Usuario y Casos de Uso
1. El usuario inicia la aplicación (`streamlit run app.py`).
2. La barra lateral permite elegir una ciudad. Por defecto, se carga **Madrid**.
3. La aplicación llama automáticamente a la API de geocodificación y luego a las de forecast y calidad de aire de Open-Meteo.
4. El panel de control dibuja las tarjetas KPI con los datos de las últimas mediciones y las gráficas Plotly correspondientes.
5. El usuario cambia el tipo de análisis en la sidebar; la aplicación resalta información específica del área o inyecta una guía rápida al respecto en el cuerpo principal.
6. El usuario interactúa con el chatbot (ej. *"¿Qué precauciones debería tomar una persona con asma hoy?"*).
7. Si la clave API está configurada, el chatbot solicita la respuesta a Gemini inyectando el prompt del sistema y el JSON de datos.
8. Si la clave API no está configurada, la interfaz muestra un banner explicativo y el chatbot procesa la pregunta localmente utilizando un diccionario inteligente de mapeo de preguntas/datos climáticos reales.

---

## 🛡️ 9. Manejo de Errores y Seguridad
- **Errores de API**: Si la llamada HTTP a Open-Meteo falla (código de estado no 200, timeout, error de red), se intercepta la excepción, se devuelve una estructura de datos predeterminada o vacía y se pinta un banner informativo `st.warning("No se pudieron cargar datos climáticos reales en este momento...")`.
- **Error de API Key**: Si `GEMINI_API_KEY` está ausente en el sistema y en el archivo `.env`, se desactiva de forma segura la llamada a Gemini, se alerta al usuario en la barra superior del chat y se deriva al fallback basado en reglas locales para no interrumpir la experiencia.
- **Protección de Datos Privados**: El proyecto usa variables de entorno locales gestionadas por `python-dotenv`. El fichero `.env` nunca se añade al repositorio gracias a `.gitignore`.
