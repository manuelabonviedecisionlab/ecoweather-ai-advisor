# Especificación del Proyecto: EcoWeather AI Advisor

## 1. Resumen del Proyecto
**EcoWeather AI Advisor** es un panel interactivo inteligente desarrollado en Streamlit que combina datos en tiempo real de pronóstico del tiempo, calidad del aire y radiación solar procedentes de la API pública y abierta de **Open-Meteo**, con un asistente conversacional de Inteligencia Artificial generativa basado en el modelo `gemini-1.5-flash` de Google.

El sistema permite a los usuarios consultar y visualizar la telemetría climática local y recibir planes de acción contextualizados sobre salud, autoconsumo solar fotovoltaico y carga inteligente de vehículos eléctricos.

---

## 2. Formulación del Problema
Los datos climatológicos y ambientales crudos (como niveles de PM2.5, NO₂, nubosidad y radiación directa en W/m²) suelen estar dispersos o ser difíciles de interpretar para ciudadanos comunes. Los usuarios requieren respuestas a preguntas prácticas cotidianas tales como:
- ¿Es hoy un buen día para aprovechar el autoconsumo con mis paneles solares?
- ¿Qué precauciones de salud debo tomar hoy si tengo asma o problemas respiratorios?
- ¿En qué horas de la semana me conviene programar la carga de mi coche eléctrico para usar energía 100% limpia?
- ¿Cuáles son las alertas de riesgo climático de la semana?

EcoWeather resuelve esta brecha de información traduciendo los datos JSON crudos en visualizaciones interactivas de Plotly y respuestas conversacionales claras en español fundamentadas en datos reales.

---

## 3. Objetivos del Proyecto
- **Integrar APIs públicas**: Consumir datos meteorológicos e índices de contaminación sin necesidad de autenticación forzada.
- **Evitar alucinaciones de la IA**: Alimentar el modelo de lenguaje (LLM) únicamente con los datos reales recuperados por la API en la consulta actual (Grounded Prompting).
- **Asegurar alta disponibilidad (Fallback)**: Implementar un motor de reglas local y offline para cuando no haya conexión de red o API key de Gemini.
- **Garantizar seguridad**: Separar por completo las credenciales privadas del código fuente utilizando variables de entorno.
- **Desarrollo Spec-Driven**: Seguir el estándar del ciclo Spec-Driven Development (SDD) para asegurar la trazabilidad y la calidad académica.

---

## 4. Requisitos Funcionales (RF)

### RF1 — Selección y Búsqueda de Ciudad
El usuario puede seleccionar una ciudad principal predefinida de una lista o escribir el nombre de cualquier ciudad del mundo. El sistema resuelve las coordenadas geográficas de forma dinámica mediante la API de geocodificación.

### RF2 — Panel Analítico de Clima
La app recupera y muestra la temperatura actual, humedad relativa, velocidad del viento y nubosidad en widgets informativos, junto a curvas temporales de predicción de temperaturas.

### RF3 — Monitorización de Calidad del Aire
El sistema consulta los niveles horarias de partículas en suspensión (PM2.5) y dióxido de nitrógeno (NO₂), calculando el nivel cualitativo de riesgo bajo el estándar de la Agencia Europea de Medio Ambiente (EEA).

### RF4 — Estimador de Potencial Solar
Visualización de curvas de radiación solar directa instantánea e históricos acumulados semanales para determinar la capacidad de generación fotovoltaica.

### RF5 — Asesor de IA Conversacional (Chatbot)
Un chatbot integrado que responde preguntas del usuario en español basándose únicamente en los datos recuperados de la API de Open-Meteo.

### RF6 — Inyección de Contexto (RAG Local)
El sistema inyecta en tiempo real el contexto de la telemetría en el prompt de sistema del LLM para asegurar respuestas exactas y libres de invención.

---

## 5. Requisitos No Funcionales (RNF)
- **Interfaz Intuitiva**: Diseño oscuro/claro limpio, responsivo y ordenado.
- **Fácil Ejecución**: Dependencias mínimas y configuración sencilla mediante entorno virtual (`venv`).
- **Arquitectura Modular**: Separación de componentes para cliente API, visualización gráfica, motor de reglas e interfaz Streamlit.
- **Robustez de Red**: Gestión de fallos de conexión HTTP y carga automática de cachés o conjuntos de datos simulados en caso de caída del servidor externo.

---

## 6. APIs y Proveedores de Datos

### 6.1 Open-Meteo Geocoding
- **Endpoint**: `https://geocoding-api.open-meteo.com/v1/search`
- **Función**: Traduce el nombre escrito de una ciudad a latitud y longitud decimal.

### 6.2 Open-Meteo Forecast
- **Endpoint**: `https://api.open-meteo.com/v1/forecast`
- **Función**: Recupera pronósticos horarios y acumulados diarios de temperatura y viento.

### 6.3 Open-Meteo Air Quality
- **Endpoint**: `https://air-quality-api.open-meteo.com/v1/air-quality`
- **Función**: Consulta material particulado PM2.5, PM10 e índices NO₂ y European AQI.

---

## 7. Arquitectura del Software
El proyecto está dividido en los siguientes módulos:
- `app.py`: Control central de la interfaz y renderizado del flujo de Streamlit.
- `src/api_client.py`: Gestiona las peticiones HTTP y las respuestas JSON de Open-Meteo.
- `src/charts.py`: Genera los gráficos de líneas y barras interactivos de Plotly.
- `src/llm_advisor.py`: Conexión con la SDK de Gemini (`google-generativeai`) y ejecución del motor de reglas offline fallback.
- `src/utils.py`: Tareas de limpieza de datos, traducción y cálculo de los límites EEA de calidad del aire.
