# Guion y Enlace del Vídeo Demostrativo (Máximo 3 Minutos)

Este documento contiene el enlace oficial al vídeo de evaluación y la guía estructurada para la presentación del proyecto individual **EcoWeather AI Advisor**.

### 🔗 Enlace al Vídeo de la Demo
🎥 **[Ver vídeo demostrativo en OneDrive](https://1drv.ms/v/c/89b36a635f70ce28/IQDnmSq-pl4URIah9H7EyuXmAabU_LzV4VUFzNAMn-krk5Y?e=84nlB5)**

---

## 🕒 Desglose de Tiempo y Guion de Voz

### 🟢 0:00–0:20 — Presentación
*   **Visual**: Pantalla mostrando la aplicación cargada en Streamlit Cloud con el selector de ciudad visible y el título principal de la aplicación.
*   **Voz en off**:
    > "Hola, soy Manuela Bonvie y este es EcoWeather AI Advisor, una aplicación desarrollada como trabajo individual del módulo de Fundamentos de Inteligencia Artificial. La app combina datos reales de Open-Meteo API con un asistente IA para generar recomendaciones de clima, calidad del aire, radiación solar, sostenibilidad y salud."

### 🔵 0:20–0:50 — Demo de la app
*   **Visual**: Mostrar la URL de Streamlit Cloud. Mover el ratón sobre el selector de ciudad y elegir una ciudad diferente (por ejemplo, Málaga o Madrid) y ver cómo carga los datos en la barra lateral.
*   **Voz en off**:
    > "Selecciono una ciudad, por ejemplo Málaga o Madrid. La aplicación consulta datos reales mediante la API de Open-Meteo y los transforma en indicadores claros para el usuario."

### 🟡 0:50–1:25 — Dashboard y gráficos
*   **Visual**: Recorrer las pestañas de "Weather", "Air Quality" y "Solar Energy", mostrando los KPIs cualitativos y cuantitativos y los gráficos interactivos de Plotly.
*   **Voz en off**:
    > "El dashboard muestra indicadores clave como temperatura, viento, calidad del aire, PM2.5, NO2 y radiación solar. Estos datos permiten entender el contexto ambiental y energético de la ciudad seleccionada."

### 🟣 1:25–2:10 — Asistente IA
*   **Visual**: Ir a la sección "AI Advisor" (Chatbot). Escribir la pregunta: *"Is today a good day to use solar panels?"* y esperar la respuesta de la IA fundamentada en los datos. Si da tiempo, hacer otra pregunta: *"What precautions should a person with asthma take today?"*.
*   **Voz en off**:
    > "El asistente IA recibe los datos reales de la API como contexto y genera recomendaciones basadas en esos datos. Si no dispone de información suficiente, debe indicarlo claramente para evitar alucinaciones."

### 🟤 2:10–2:40 — Documentación SDD
*   **Visual**: Cambiar a la pestaña del repositorio GitHub del proyecto y abrir brevemente los archivos obligatorios: `docs/SPECIFICATIONS.md`, `task.md`, `memory.md` y `walkthrough.md`.
*   **Voz en off**:
    > "El proyecto se ha desarrollado siguiendo la metodología Spec-Driven Development (SDD). El repositorio incluye especificaciones técnicas completas, un checklist de tareas interactivo, el diario de decisiones de arquitectura ADR y el walkthrough de entrega."

### 🔴 2:40–3:00 — Seguridad y cierre
*   **Visual**: Mostrar los archivos `.env.example` y `.gitignore` del proyecto para demostrar que no se versionan secretos.
*   **Voz en off**:
    > "Las claves privadas no se suben a GitHub. La API key de Gemini se gestiona de forma segura mediante variables de entorno en local y Streamlit Secrets en producción. Esta demo muestra el producto funcional, la integración de la API pública, el asistente IA y toda la documentación requerida."

---

## 📋 Checklist de Grabación

Antes de pulsar el botón de grabación, asegúrate de comprobar cada uno de estos puntos:

- [ ] **Streamlit Cloud**: Abrir la aplicación y comprobar que carga sin retrasos.
- [ ] **Selector de ciudad**: Probar previamente el cambio de ciudad y confirmar que la API de Open-Meteo responde correctamente.
- [ ] **Asistente IA**: Probar a realizar una consulta y verificar que responde correctamente (sea con Gemini o usando el fallback si no hay clave configurada).
- [ ] **Estructura en GitHub**: Abrir la pestaña del repositorio en otra pestaña del navegador.
- [ ] **Documentos listos**: Tener preparados para visualización rápida `SPECIFICATIONS.md`, `task.md`, `memory.md` y `walkthrough.md`.
- [ ] **Sin claves expuestas**: Confirmar visualmente que en ningún archivo ni consola se expone ninguna API Key real de Gemini.
- [ ] **Formato de vídeo**: Configurar la grabación de pantalla en formato horizontal (preferiblemente 1080p).
- [ ] **Límite de tiempo**: Ajustar un cronómetro para asegurar una duración máxima de 3 minutos.
