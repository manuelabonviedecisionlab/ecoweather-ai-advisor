# Informe de Pruebas y Validación: EcoWeather AI Advisor

Este documento describe la estrategia de pruebas, los casos ejecutados y los resultados de validación del proyecto **EcoWeather AI Advisor** para la entrega final.

---

## 1. Estrategia de Pruebas
Para garantizar que la aplicación cumple con todos los requisitos funcionales y de seguridad bajo la metodología **Spec-Driven Development (SDD)**, se implementó un plan de pruebas en dos niveles:

1. **Pruebas Unitarias Automatizadas**: Validaciones en Python que verifican de forma matemática el procesamiento de datos, cálculos cualitativos de calidad de aire (EEA) e integridad del motor de reglas local.
2. **Pruebas de Integración Manuales**: Navegación directa en la interfaz de Streamlit para validar búsquedas de ciudades, renderizado de gráficos de Plotly, simulación de caídas de red y respuestas del chatbot conversacional.

---

## 2. Pruebas Unitarias Automatizadas
Las pruebas se ubican en el archivo `tests/test_app.py`.

### Ejecución de Pruebas
Para correr el conjunto de pruebas unitarias dentro del entorno virtual:
```bash
python -m unittest tests/test_app.py
```

### Casos de Prueba Verificados
- **`test_calculate_aqi_level`**: Valida que los niveles cualitativos de calidad del aire ("Excelente", "Bueno", "Moderado", "Deficiente", "Muy Deficiente") se asignen correctamente según las concentraciones de PM2.5 y NO₂ dictaminadas por la Agencia Europea de Medio Ambiente.
- **`test_clean_weather_data_handles_empty`**: Asegura que las respuestas vacías o corruptas del servidor API no generen excepciones críticas ni bloqueen la app.
- **`test_clean_weather_data_with_values`**: Comprueba que la estructura cruda JSON se transforme correctamente en DataFrames estructurados de Pandas.
- **`test_geocoding_fallback`**: Valida que las búsquedas de ciudades inexistentes o vacías recurran de forma segura a coordenadas por defecto (Madrid).
- **`test_local_rules_engine`**: Valida la coherencia de las respuestas en español emitidas por el motor heurístico local (sin conexión a internet).

---

## 3. Pruebas de Integración Manuales

### 3.1 Búsqueda Dinámica de Ciudades
- **Acción**: Seleccionar una ciudad de la lista predefinida ("Málaga"), luego realizar una búsqueda textual de una ciudad española no listada ("Granada") y finalmente ingresar un texto inválido ("Atlantis").
- **Resultado**: Málaga y Granada cargaron coordenadas y datos meteorológicos en tiempo real al instante. "Atlantis" lanzó una advertencia amistosa en el dashboard y recurrió de forma segura a Madrid, impidiendo que la pantalla se quedara en blanco o se congelara.

### 3.2 Simulación de Caída de Servidor (Downtime)
- **Acción**: Interrumpir temporalmente la conexión de red durante la llamada de API en el código.
- **Resultado**: La aplicación Streamlit detectó la excepción, mostró un banner informativo (*"⚠️ Error de conexión con Open-Meteo. Usando datos de clima locales simulados."*) y cargó un conjunto de datos estáticos limpios en memoria, manteniendo operativos los gráficos de Plotly y el chatbot.

### 3.3 Aislamiento de Claves de API y Motor Fallback
- **Acción**: Iniciar la app sin la variable `GEMINI_API_KEY` en el archivo `.env`.
- **Resultado**: El panel lateral de Streamlit mostró el estado `🟡 Motor de Reglas Local (Offline)`. Al preguntar sobre paneles solares, el chatbot respondió de inmediato en español basándose en las reglas heurísticas estáticas del archivo `llm_advisor.py`.
- **Acción**: Configurar una clave real en `.env` y reiniciar la app.
- **Resultado**: El estado del panel lateral cambió a `🟢 Gemini Conectado`. El chatbot respondió a las preguntas con lenguaje natural dinámico fundamentado directamente en los datos del clima de la ciudad.

---

## 4. Matriz de Resultados de Pruebas

| ID de Prueba | Requisito Relacionado | Descripción | Entrada | Resultado Esperado | Estado |
|---|---|---|---|---|---|
| **T-001** | RF1 — Búsqueda de Ciudad | Validar resolución de coordenadas | "Málaga", "Zaragoza" | Coordenadas e información de país mostradas | **PASADO** |
| **T-002** | RF2-RF4 — API Data | Petición de forecast y calidad de aire | Peticiones HTTP a API | JSON estructurado válido o mock en fallback | **PASADO** |
| **T-003** | RF5 — Dashboard | Renderizado de gráficos de Plotly | DataFrame de Pandas | Curvas temporales de Plotly interactivos | **PASADO** |
| **T-004** | RF6 — Chatbot AI | Responder preguntas basadas en datos | Consultas del usuario | Respuesta conversacional coherente en español | **PASADO** |
| **T-005** | RF7 — Inyección de RAG | Grounding de telemetría Open-Meteo | JSON de Open-Meteo | LLM responde estrictamente sobre el contexto | **PASADO** |
| **T-006** | RF8 — Fallback offline | Manejo de caídas de red o falta de clave | Apagar red / Sin clave | Banner de aviso y carga de motor local | **PASADO** |
| **T-007** | RF9 — Seguridad | Excluir claves de control de versiones | Archivo `.env` | La clave no se sube a GitHub; leída desde config | **PASADO** |
