# =============================================================================
# EcoWeather AI Advisor — Smart Climate, Air Quality & Sustainability Assistant
# Copyright (c) 2026 Manuela Bonvie
# Licensed under the All rights reserved License. See LICENSE for details.
# Built with dbv-specs-ops · https://github.com/davidbuenov/dbv-specs-ops
# =============================================================================

# 🚶 Walkthrough & Manual de Ejecución

Este documento resume lo construido, las pruebas de calidad realizadas y el proceso de ejecución de **EcoWeather AI Advisor**.

---

## 🚀 1. Qué se ha construido
Una aplicación de cuadro de mando e inteligencia artificial autocontenida que consume datos climáticos y ambientales en tiempo real y los cruza con un asistente virtual de IA:
1. **Capa de APIs**: Integración con Open-Meteo para geocodificar y consultar variables de temperatura, humedad, viento, radiación solar y calidad del aire (PM2.5, NO2).
2. **Dashboard Interactivo**: Construido en Streamlit, con tarjetas de métricas visuales (KPI cards) y gráficos interactivos interactivos generados por Plotly.
3. **Chatbot con Inteligencia Artificial**: Integrado con Google Gemini utilizando un prompt de sistema rígido para evitar alucinaciones, complementado con un motor local de fallback.
4. **Seguridad Integrada**: Carga de credenciales aislada de forma segura usando variables de entorno con `python-dotenv` y exclusión de Git.

---

## 📦 2. Cómo se ejecuta la aplicación

### Requisitos previos
- Tener instalado Python (versión 3.9 o superior).
- Contar con una clave de API de Google Gemini (opcional pero recomendada para probar la IA).

### Instrucciones de Arranque
1. Acceder al directorio del proyecto:
   ```bash
   cd projects/ecoweather-ai-advisor/
   ```
2. Crear un entorno virtual de Python:
   ```bash
   python -m venv venv
   ```
3. Activar el entorno virtual:
   - **En Windows**:
     ```powershell
     .\venv\Scripts\activate
     ```
   - **En macOS / Linux**:
     ```bash
     source venv/bin/activate
     ```
4. Instalar las dependencias del archivo `requirements.txt`:
   ```bash
   pip install -r requirements.txt
   ```
5. Configurar el archivo de entorno:
   - Copiar el archivo `.env.example` como `.env`.
   - Editar `.env` y configurar tu `GEMINI_API_KEY`.
6. Lanzar la interfaz de Streamlit:
   ```bash
   streamlit run app.py
   ```

---

## 🧪 3. Pruebas y Validación Realizadas
- **Validación de Datos**: Pruebas de llamadas HTTP de Open-Meteo usando diferentes nombres de ciudad para comprobar geocodificación.
- **Robustez sin Clave**: Prueba de ejecución desconectando la clave API de Gemini. Se validó que Streamlit no arrojó errores y el chatbot de fallback local contestó correctamente basándose en datos reales.
- **Validación del Chatbot con IA**: Pruebas de preguntas específicas ("¿Es buen día para paneles solares hoy?") verificando que el modelo Gemini 1.5 responde utilizando únicamente los datos reales y advierte si falta información relevante.

---

## 🎥 4. Guion del Vídeo Demostrativo (Máx. 3 Minutos)
1. **Segundos 0-30**: Introducción a la aplicación **EcoWeather AI Advisor**, mostrando la interfaz inicial y la barra lateral de configuración.
2. **Segundos 30-75**: Selección de ciudad (ej. Sevilla) y demostración de la carga de datos en vivo de Open-Meteo. Visualización de los KPIs y recorrido por los gráficos interactivos de Plotly.
3. **Segundos 75-135**: Conversación con el chatbot de IA. Envío de preguntas complejas (ej. asma, paneles solares) y revisión de la respuesta alineada con los KPIs mostrados en pantalla.
4. **Segundos 135-180**: Explicación breve de la arquitectura del código, la seguridad con `.env` e ignore en git, y la documentación del proyecto utilizando la metodología SDD.

---

## 🛑 5. Limitaciones y Mejoras Futuras
- **Base de datos de historial**: Actualmente las conversaciones se guardan en el estado de sesión de Streamlit; se podrían guardar en una base de datos local (SQLite) en futuras versiones.
- **Geocodificación internacional**: Limitada temporalmente a ciudades españolas para mantener la simplicidad, pero escalable fácilmente.
