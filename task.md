# Tareas: EcoWeather AI Advisor (Primera Fase)

## ⏳ Pendiente (Backlog)
- `[ ]` Conectar cliente API real con Open-Meteo (`src/api_client.py`).
- `[ ]` Diseñar y pintar gráficos interactivos en Plotly (`src/charts.py`).
- `[ ]` Integrar llamadas seguras al SDK de Gemini (`src/llm_advisor.py`).
- `[ ]` Desarrollar el motor heurístico local de fallback en caso de falta de API Key.
- `[ ]` Acoplar dashboard dinámico en Streamlit (`app.py`) con visualizaciones por tipo de análisis.
- `[ ]` Realizar pruebas unitarias de llamadas HTTP y simulaciones.
- `[ ]` Grabar vídeo demostrativo final de 3 minutos.

## 🏗 En Curso
- `[ ]` Ninguna.

## ✅ Completadas
- `[x]` Definir caso de uso y requisitos de la evaluación.
- `[x]` Crear especificaciones técnicas y arquitectura de software (`docs/SPECIFICATIONS.md`).
- `[x]` Definir fuentes de datos y endpoints de Open-Meteo (`docs/data-sources.md`).
- `[x]` Diseñar prompts de sistema e inyección de contexto (`docs/prompt-design.md`).
- `[x]` Crear la estructura limpia de directorios (`src/`, `docs/`, `assets/`).
- `[x]` Crear archivo `requirements.txt` con las dependencias base.
- `[x]` Crear archivo `.env.example` y asegurar el aislamiento en `.gitignore`.
- `[x]` Implementar `app.py` mínimo funcional y esqueletos de código en `src/`.
- `[x]` Escribir `README.md` inicial completo con instrucciones de instalación y uso.

---

## 📸 Snapshot de Contexto
- **Próximo Paso**: Conectar el cliente `api_client.py` con la API pública de Open-Meteo para geocodificación de ciudades y consulta de variables.
