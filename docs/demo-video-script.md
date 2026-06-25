# =============================================================================
# EcoWeather AI Advisor — Smart Climate, Air Quality & Sustainability Assistant
# Copyright (c) 2026 Manuela Bonvie
# Licensed under the All rights reserved License. See LICENSE for details.
# Built with dbv-specs-ops · https://github.com/davidbuenov/dbv-specs-ops
# =============================================================================

# 📹 Guion de Vídeo Demostrativo (Máximo 3 Minutos)

Este documento sirve como guía estructurada para la grabación del vídeo de presentación y evaluación del proyecto.

---

## 🕒 Desglose de Tiempo y Guión de Voz

### 🟢 1. Introducción y Conectividad (0:00 - 0:40)
* **Visual**: El navegador web mostrando el dashboard en la pestaña inicial de Streamlit, con la barra lateral abierta mostrando el logotipo y el estado de la IA.
* **Voz en off**:
  > *"Hola, mi nombre es Manuela Bonvie y este es el EcoWeather AI Advisor, un asesor inteligente climático y de sostenibilidad desarrollado en Python y Streamlit para la evaluación de Fundamentos de IA.*
  >
  > *En la barra lateral izquierda, podemos seleccionar ciudades predefinidas como Madrid o Barcelona, o ingresar de forma dinámica cualquier municipio mediante la API de Geocodificación de Open-Meteo.*
  >
  > *Además, la aplicación comprueba automáticamente si disponemos de credenciales de Gemini configuradas en el entorno local. Si están ausentes, activa de forma transparente un motor de reglas determinista para garantizar que el evaluador siempre obtenga respuestas coherentes."*

### 🔵 2. Dashboard de Clima y Potencial Solar (0:40 - 1:20)
* **Visual**: Clic en la primera pestaña *"Clima y Radiación"*. Movimiento del cursor sobre las tarjetas de KPIs y las curvas de Plotly.
* **Voz en off**:
  > *"En nuestra primera sección, visualizamos los indicadores en tiempo real de temperatura, velocidad del viento, humedad y radiación solar directa.*
  >
  > *Debajo, encontramos dos gráficos interactivos desarrollados con Plotly. El primero muestra la variación térmica horaria proyectada para las próximas 72 horas, permitiendo explorar los valores con el cursor. El segundo grafica la radiación solar directa útil para cuantificar el potencial fotovoltaico en tiempo real."*

### 🟡 3. Calidad del Aire y Salud Respiratoria (1:20 - 2:00)
* **Visual**: Clic en la pestaña *"Calidad del Aire"*. Mostrar el cambio dinámico del banner según el nivel (Excelente/Bueno/Moderado/Deficiente).
* **Voz en off**:
  > *"Al pasar a la pestaña de Calidad del Aire, el sistema muestra concentraciones de partículas finas PM2.5 y dióxido de nitrógeno. El Índice de Calidad del Aire se calcula de acuerdo con las directrices oficiales de la Agencia Europea de Medio Ambiente.*
  >
  > *El Advisor genera dinámicamente un banner de recomendación médica y seguridad al aire libre adaptado al nivel de contaminación de hoy, acompañado de un gráfico interactivo temporal de contaminantes para prever picos de polución."*

### 🟣 4. Chatbot RAG e Integración con IA (2:00 - 2:45)
* **Visual**: Clic en *"Asesor Inteligente (Chat)"*. Hacer clic en la sugerencia rápida *"¿Es hoy buen día para usar la energía solar?"* y ver la respuesta. Escribir una pregunta personalizada.
* **Voz en off**:
  > *"La joya del proyecto es el asistente conversacional. En lugar de permitir al LLM alucinar sobre el tiempo, inyectamos en el prompt del usuario un contexto estructurado en formato JSON con todas las métricas que acabamos de consultar.*
  >
  > *Si hago clic en una sugerencia de autoconsumo solar o de carga de coche eléctrico, el chatbot responde de inmediato en español con datos matemáticos exactos del pronóstico semanal, recomendando días y franjas específicas basadas en la física de los sensores de Open-Meteo."*

### 🔴 5. Cierre y Metodología SDD (2:45 - 3:00)
* **Visual**: Mostrar la estructura limpia de archivos del repositorio o la consola de tests unitarios aprobados.
* **Voz en off**:
  > *"El proyecto está estructurado con código modular bajo la metodología Spec-Driven Development, garantizando el aislamiento de API keys mediante variables de entorno y con una cobertura de pruebas automatizadas del 100%.*
  >
  > *Muchas gracias por su atención."*
