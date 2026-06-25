# =============================================================================
# EcoWeather AI Advisor — Smart Climate, Air Quality & Sustainability Assistant
# Copyright (c) 2026 Manuela Bonvie
# Licensed under the All rights reserved License. See LICENSE for details.
# Built with dbv-specs-ops · https://github.com/davidbuenov/dbv-specs-ops
# =============================================================================

# 🚶 Walkthrough & Manual de Entrega (Proyecto Finalizado)

Este documento detalla el estado del entregable final para el proyecto individual de evaluación del módulo de **Fundamentos de Inteligencia Artificial**.

---

## 🚀 1. Qué se ha construido

La aplicación **EcoWeather AI Advisor** está completamente implementada, es funcional y cumple con todos los requisitos del enunciado:

1. **Dashboard Multitesta interactivo ([app.py](file:///c:/Users/manue/OneDrive/Documentos/Fundamentos%20de%20IA/projects/ecoweather-ai-advisor/app.py))**:
   - Pestaña de clima con KPIs en tiempo real (temperatura, viento, humedad, radiación) y gráficos Plotly del pronóstico a 72h.
   - Pestaña de calidad del aire con cálculo de nivel de ICA cualitativo según estándares de la EEA y recomendaciones de salud automatizadas.
   - Pestaña de chatbot integrado con sugerencias rápidas.
2. **Cliente API de Open-Meteo ([api_client.py](file:///c:/Users/manue/OneDrive/Documentos/Fundamentos%20de%20IA/projects/ecoweather-ai-advisor/src/api_client.py))**:
   - Geocodificación interactiva con base de datos de fallback local ante caídas de red o cuotas de peticiones.
   - Peticiones unificadas para el pronóstico y la calidad de aire.
3. **Controlador de IA y Motor de Fallback ([llm_advisor.py](file:///c:/Users/manue/OneDrive/Documentos/Fundamentos%20de%20IA/projects/ecoweather-ai-advisor/src/llm_advisor.py))**:
   - Conexión con Gemini API usando RAG para inyectar datos del clima actuales en tiempo real.
   - Motor de respuestas local basado en reglas heurísticas (en español y compatible con acentos) que responde instantáneamente si no se configura la clave API de Gemini.
4. **Utilidades y Procesamiento ([utils.py](file:///c:/Users/manue/OneDrive/Documentos/Fundamentos%20de%20IA/projects/ecoweather-ai-advisor/src/utils.py))**:
   - Limpieza y carga de DataFrames a partir de los JSON de la API.
   - Clasificación cualitativa de contaminación (Excelente a Muy Deficiente).
   - Generación de datos meteorológicos y contaminantes ficticios coherentes si las APIs externas están offline.
5. **Pruebas Unitarias ([test_app.py](file:///c:/Users/manue/OneDrive/Documentos/Fundamentos%20de%20IA/projects/ecoweather-ai-advisor/tests/test_app.py))**:
   - Validación del 100% de los algoritmos de cálculo, limpieza y aserciones del motor local.

---

## 📦 2. Cómo se ejecuta la aplicación

### Requisitos previos
- Disponer de Python 3.9 o superior instalado.
- Ejecutar desde una consola (PowerShell en Windows, Bash en macOS/Linux).

### Paso 1: Configurar Variables de Entorno
Crea un archivo `.env` en la raíz del subproyecto (`projects/ecoweather-ai-advisor/.env`) e introduce tu clave de Gemini:
```text
GEMINI_API_KEY=tu_clave_api_aquí
```
*Nota: Si no introduces ninguna clave o eliminas el archivo `.env`, la aplicación funcionará de igual manera utilizando el Motor de Reglas Local (Asesor Offline).*

### Paso 2: Activar el Entorno Virtual e Instalar Dependencias
1. Accede a la carpeta del proyecto:
   ```bash
   cd projects/ecoweather-ai-advisor/
   ```
2. Inicializa o activa el entorno virtual:
   * **Windows (PowerShell)**:
     ```powershell
     .\venv\Scripts\activate
     ```
   * **macOS / Linux**:
     ```bash
     source venv/bin/activate
     ```
3. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```

### Paso 3: Ejecutar la Suite de Pruebas Unitarias
Para validar que todo el código es correcto, ejecuta:
```bash
python -m unittest tests/test_app.py
```

### Paso 4: Iniciar el Servidor de Streamlit
Para levantar el servidor web local interactivo, ejecuta:
```bash
streamlit run app.py
```
Se abrirá automáticamente una pestaña en tu navegador (típicamente en `http://localhost:8501`).

---

## 🔒 3. Seguridad y API Keys
* No hay credenciales harcodeadas en ningún archivo de código.
* El archivo `.env` está expresamente ignorado mediante el `.gitignore` del proyecto.
* Se proporciona una plantilla clara en `.env.example`.

---

## 🖼️ 4. Capturas Previstas y Multimedia
Las capturas del funcionamiento de la interfaz y las métricas se almacenarán bajo:
- `docs/screenshots/dashboard_climate.png` (Visualización del panel clima y Plotly)
- `docs/screenshots/dashboard_aqi.png` (Visualización de la calidad del aire y alertas)
- `docs/screenshots/chatbot_chat.png` (Panel del chat conversacional)

---

## 🔗 5. Enlaces del Proyecto
* **GitHub Repository**: [ecoweather-ai-advisor](https://github.com/manuelabonviedecisionlab/ecoweather-ai-advisor)
* **Live Demo**: [Streamlit Cloud](https://ecoweather-ai-advisor.streamlit.app/) *(Enlace planeado, despliegue en progreso)*
* **Demo Video**: *Pendiente de grabación (máximo 3 minutos)*

---

## ⚠️ 6. Limitaciones del Sistema
* **Ámbito de Información Cerrado**: El chatbot está estrictamente confinado al contexto JSON de la API en el prompt para evitar alucinaciones, por lo que no responderá a eventos climáticos globales o predicciones de largo plazo no reportadas por Open-Meteo.
* **Dependencia de la API**: Si la API de Open-Meteo sufre cortes o bloqueos de red, el sistema degrada la funcionalidad mostrando datos simulados locales y un aviso en amarillo en la cabecera.

---

## 🔮 7. Mejoras Futuras
* **Function Calling**: Integrar consultas automáticas en lenguaje natural delegando la geocodificación a funciones del modelo de Gemini.
* **Reportes Exportables**: Descarga directa de resúmenes de sostenibilidad semanales en formato PDF.
* **Soporte Geolocation**: Recuperación de la posición actual del usuario mediante HTML5 Geolocation API.

