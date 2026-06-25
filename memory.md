# =============================================================================
# EcoWeather AI Advisor — Smart Climate, Air Quality & Sustainability Assistant
# Copyright (c) 2026 Manuela Bonvie
# Licensed under the All rights reserved License. See LICENSE for details.
# Built with dbv-specs-ops · https://github.com/davidbuenov/dbv-specs-ops
# =============================================================================

# 🧠 Diario de Decisiones: EcoWeather AI Advisor

Este diario registra las decisiones de diseño técnico, la justificación de la arquitectura adoptada, las lecciones aprendidas y el historial de incidencias resueltas durante el desarrollo de la aplicación **EcoWeather AI Advisor**.

---

## 🏗️ 1. Decisiones de Arquitectura

### 1.1 Elección de Streamlit como Framework
- **Decisión**: Utilizar **Streamlit** en lugar de construir un frontend completo en React/Vite con un backend independiente en Express/FastAPI para esta evaluación individual.
- **Justificación**: Streamlit permite crear interfaces de datos dinámicas con muy pocas líneas de código Python puro, facilitando la creación rápida de visualizaciones e interacciones complejas. Además, al tratarse de un entorno académico con requerimientos de despliegue y demo rápidos, la integración de gráficos de Plotly y la gestión del estado del chat se realizan de forma nativa e integrada.

### 1.2 Integración directa de Open-Meteo API
- **Decisión**: Usar la API pública gratuita **Open-Meteo** para consultar datos meteorológicos, radiación solar y calidad del aire.
- **Justificación**: A diferencia de otras APIs (como OpenWeatherMap o WeatherAPI), Open-Meteo no requiere el registro de claves de API ni autenticación previa para consultas de pronósticos estándar. Esto elimina barreras de despliegue para los evaluadores académicos y reduce el riesgo de filtración de claves. Soporta geocodificación y proporciona índices ambientales detallados en formato JSON estructurado.

### 1.3 Uso de Google Gemini (gemini-1.5-flash) como LLM
- **Decisión**: Integrar el SDK oficial de **google-generativeai** utilizando el modelo `gemini-1.5-flash` a través de variables de entorno.
- **Justificación**: El modelo `gemini-1.5-flash` es rápido, altamente competente en tareas de razonamiento con contexto cerrado (RAG simplificado) y gratuito/de muy bajo coste bajo los límites de la API de Gemini. Cumple perfectamente el rol de EcoWeather AI Advisor interpretando datos meteorológicos inyectados directamente en formato JSON.

### 1.4 Aislamiento de Variables de Entorno con python-dotenv
- **Decisión**: Almacenar la variable `GEMINI_API_KEY` en un archivo `.env` local e ignorarlo de forma estricta mediante `.gitignore`, proporcionando un archivo `.env.example` de plantilla.
- **Justificación**: Garantiza el cumplimiento de las normas de seguridad de software al prevenir la filtración de secretos a repositorios públicos de GitHub, manteniendo flexibilidad para configurar la clave en diferentes entornos locales o plataformas de nube.

---

## ⚠️ 2. Problemas Detectados y Soluciones Aplicadas

### 2.1 Ausencia de GEMINI_API_KEY en el Entorno del Evaluador
- **Problema**: El evaluador podría ejecutar la aplicación sin configurar la variable `GEMINI_API_KEY`, provocando una excepción fatal que impediría la ejecución del dashboard.
- **Solución**: Diseñar un controlador de IA flexible (`llm_advisor.py`) que comprueba la validez de la clave API al inicio. Si no está configurada, se renderiza una advertencia visual destacada en Streamlit y el chatbot cambia de forma transparente a un motor de reglas local. Este motor procesa las preguntas estructuradas del usuario basándose en los datos climáticos actuales de la API de Open-Meteo, evitando la caída de la aplicación.

### 2.2 Geocodificación Lenta o Fallida de Ciudades
- **Problema**: Si la API de geocodificación de Open-Meteo sufre de latencia alta o está caída, la aplicación no podrá obtener las coordenadas y los gráficos de Streamlit fallarán.
- **Solución**: Programar una base de datos local de fallbacks para las ciudades disponibles en el selector (Madrid, Barcelona, Valencia, Sevilla, Bilbao). Si la petición HTTP a la API de geocodificación falla, el sistema recupera inmediatamente las coordenadas por defecto guardadas en local, garantizando la carga del dashboard sin interrupciones.
