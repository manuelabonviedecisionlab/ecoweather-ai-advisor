# =============================================================================
# EcoWeather AI Advisor — Smart Climate, Air Quality & Sustainability Assistant
# Copyright (c) 2026 Manuela Bonvie
# Licensed under the All rights reserved License. See LICENSE for details.
# Built with dbv-specs-ops · https://github.com/davidbuenov/dbv-specs-ops
# =============================================================================

# 🧠 Diario de Decisiones (Memory): EcoWeather AI Advisor

Este diario registra el historial de decisiones técnicas adoptadas en la concepción y diseño arquitectónico del proyecto, asegurando la persistencia de contexto.

---

## 🏗️ 1. Registro de Decisiones Técnicas

### 1.1 Elección de Streamlit como Framework (Fase 1)
- **Decisión**: Utilizar **Streamlit** como la tecnología central del frontend y de la interfaz de usuario.
- **Justificación**: Permite un desarrollo rápido en Python, integrando componentes visuales (gráficos de Plotly, tarjetas de KPI y chats conversacionales) de forma nativa sin requerir un servidor web desacoplado en Node.js/React. Es idóneo para proyectos de evaluación rápida y demostración académica.

### 1.2 Integración directa de Open-Meteo API (Fase 1)
- **Decisión**: Utilizar la API abierta de **Open-Meteo** para la descarga de variables meteorológicas, de radiación solar y calidad del aire.
- **Justificación**: Al no requerir claves de API ni registro para la cuota estándar, facilita al evaluador el arranque inmediato del software sin configuraciones de terceros complejas, aumentando la portabilidad.

### 1.3 Aislamiento de Credenciales de Gemini API (Fase 1)
- **Decisión**: La integración con Gemini requiere el uso de la variable `GEMINI_API_KEY` extraída de un archivo `.env` local, el cual está estrictamente excluido en el control de versiones `.gitignore`.
- **Justificación**: Garantiza la seguridad de las claves de la IA y evita el bloqueo o filtrado accidental de recursos de facturación a repositorios públicos de GitHub.

### 1.4 Arquitectura Modular en Tres Capas (Fase 1)
- **Decisión**: Separar el código en `src/api_client.py` (datos de red), `src/charts.py` (diseño de Plotly), `src/llm_advisor.py` (Gemini e inteligencia) y `src/utils.py` (formateo y cálculos lógicos).
- **Justificación**: Mantiene el principio de única responsabilidad de diseño y permite probar las funciones de geocodificación y fallbacks de forma aislada sin levantar la interfaz gráfica.

---

## ⚠️ 2. Mitigación de Riesgos Planificada

1.  **Ausencia de Clave de API de Gemini**:
    *   *Riesgo*: Que la aplicación se rompa al iniciarse si el profesor no configura la clave de API.
    *   *Solución*: Implementar un motor de fallbacks heurístico en `llm_advisor.py` que responda localmente a base de reglas si no hay clave de API configurada.
2.  **Límites de Peticiones y Caídas de Open-Meteo**:
    *   *Riesgo*: Latencia o inactividad de los servidores de Open-Meteo.
    *   *Solución*: Añadir una caché de Streamlit y un diccionario local de coordenadas de ciudades principales (Madrid, Barcelona, Valencia, Sevilla, Bilbao).
