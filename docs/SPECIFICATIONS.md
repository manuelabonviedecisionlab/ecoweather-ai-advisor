# =============================================================================
# EcoWeather AI Advisor — Smart Climate, Air Quality & Sustainability Assistant
# Copyright (c) 2026 Manuela Bonvie
# Licensed under the All rights reserved License. See LICENSE for details.
# Built with dbv-specs-ops · https://github.com/davidbuenov/dbv-specs-ops
# =============================================================================

# 📋 Especificaciones del Proyecto: EcoWeather AI Advisor

**Smart Climate, Air Quality & Sustainability Assistant**

---

## 🎯 1. Objetivo del Producto
El proyecto **EcoWeather AI Advisor** consiste en un dashboard interactivo y un asistente virtual de IA (chatbot) diseñado para la evaluación del módulo de Fundamentos de IA. Su propósito es integrar datos meteorológicos, de radiación solar y calidad del aire en tiempo real obtenidos de una API pública, y procesarlos mediante un LLM (modelo Gemini) para emitir recomendaciones personalizadas de salud, energía y sostenibilidad de forma segura y controlada.

---

## 👥 2. Usuarios Objetivo
- **Evaluadores Académicos**: Profesores y tutores que califican la arquitectura del software, la seguridad en la gestión de claves API, el diseño de prompts y la robustez técnica del proyecto.
- **Ciudadanos y Usuarios Domésticos**: Personas interesadas en optimizar el uso de energía renovable (paneles solares), cargar vehículos eléctricos de forma sostenible, o planificar actividades exteriores basadas en la calidad del aire (ej. asmáticos o deportistas).

---

## ✨ 3. Requisitos Funcionales (Fase Final)

### A. Sidebar (Barra Lateral)
- Selector de Ciudad (Madrid, Barcelona, Valencia, Sevilla, Bilbao).
- Selector de País (España - fijo).
- Selector de Tipo de Análisis:
  - Clima
  - Calidad del aire
  - Radiación solar
  - Recomendación energética
  - Recomendación de salud
  - Resumen ejecutivo

### B. Dashboard Visual y KPIs
- Métricas principales en la cabecera:
  - Temperatura actual, máxima semanal y mínima semanal.
  - Velocidad del viento e índice de humedad.
  - Radiación solar activa.
  - Niveles de contaminantes (PM2.5, NO₂) y calidad del aire (AQI).

### C. Visualización de Gráficos (Plotly)
- Gráfico de temperatura por horas (últimas 24 horas y forecast).
- Gráfico de la evolución del Índice de Calidad del Aire (AQI).
- Gráfico de radiación solar diaria (potencial fotovoltaico).
- Gráfico de comparación semanal de temperaturas.

### D. Chatbot IA
- Ventana conversacional de chat interactiva que conserve el historial de mensajes de la sesión.
- Lógica RAG (Generación Aumentada por Recuperación) simplificada: inyección automática del JSON de datos climáticos de la API en el prompt del chatbot.
- **Instrucción de Sistema restrictiva**: La IA debe responder basándose exclusivamente en el contexto provisto por la API, sin alucinaciones.
- **Manejo de Fallback**: Si no existe una clave de API Key en el entorno, el chatbot no se rompe; muestra un aviso de alerta y utiliza un motor de reglas predefinido en local.

---

## 🛡️ 4. Seguridad y Gestión de Entorno
- Aislamiento estricto de secretos y credenciales utilizando variables de entorno (`.env` con `GEMINI_API_KEY`).
- Exclusión total en control de versiones Git mediante reglas en `.gitignore`.
- Suministro de `.env.example` para que el evaluador inserte su propia clave.
