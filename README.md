# EcoWeather AI Advisor – MBonvie DecisionLab

### Asistente Inteligente de Clima, Calidad del Aire y Sostenibilidad

Este proyecto ha sido desarrollado como entrega académica final para la asignatura **Fundamentos de Inteligencia Artificial**. La aplicación implementa un prototipo funcional basado en datos en tiempo real siguiendo la metodología **Spec-Driven Development (SDD)**.

---

## 🎥 Vídeo demo
Demo funcional en video del proyecto EcoWeather AI Advisor (máximo 3 minutos):  
👉 **[Ver vídeo demo en OneDrive](https://1drv.ms/v/c/89b36a635f70ce28/IQDnmSq-pl4URIah9H7EyuXmAabU_LzV4VUFzNAMn-krk5Y?e=84nlB5)**

## 🚀 App desplegada
Acceso directo al prototipo activo en producción:  
👉 **[Ver app desplegada en Streamlit Cloud](https://ecoweather-ai-advisor-9pe4y8cudhlsegrvwctxvz.streamlit.app)**

---

## 🎯 Objetivo del proyecto
El objetivo de **EcoWeather AI Advisor** es proporcionar un asesor conversacional y un panel analítico interactivo que traduzca datos climatológicos y ambientales complejos en tiempo real en recomendaciones de sostenibilidad y salud personalizadas, permitiendo a los usuarios optimizar sus hábitos cotidianos de manera autónoma y basada en datos.

## ⚠️ Problema que resuelve
La dificultad para interpretar datos ambientales crudos de meteorología, radiación y calidad del aire. Los ciudadanos carecen de una herramienta unificada que les indique cómo optimizar el uso de energía solar, cuándo realizar cargas eficientes de vehículos eléctricos o cómo proteger su salud ante picos de contaminación (PM2.5, PM10, NO2) o índices de radiación UV extremos. EcoWeather unifica estos flujos de datos en un "semáforo operativo" y un asesor de lenguaje natural.

---

## 📊 Fuentes de datos utilizadas
El sistema consume datos públicos reales e instantáneos de las siguientes APIs de **Open-Meteo**:
- **Geocoding API**: Resolución dinámica de coordenadas geográficas (latitud, longitud y elevación) a partir de nombres de ciudades en texto libre.
- **Weather Forecast API**: Predicciones meteorológicas horarias y semanales de temperatura, humedad relativa, nubosidad y velocidad del viento.
- **Air Quality API**: Monitorización de material particulado (PM2.5, PM10) y dióxido de nitrógeno (NO2), catalogando la calidad del aire según los rangos del estándar de la **Agencia Europea de Medio Ambiente (EEA)**.
- **Solar Radiation API**: Telemetría de radiación directa instantánea y acumulados solares de onda corta para modelado fotovoltaico.

---

## 🧠 Uso de Inteligencia Artificial
- **Modelo Generativo**: Utiliza el modelo `gemini-1.5-flash` mediante la SDK oficial de Google Generative AI (`google-generativeai`).
- **Grounded Prompting**: Para evitar la alucinación (un problema común en modelos LLM cuando se les pregunta sobre datos en tiempo real), la API de Gemini es alimentada estrictamente con los JSON de telemetría de Open-Meteo correspondientes a la consulta actual. El sistema instruye al modelo a responder única y exclusivamente en base a ese contexto.
- **Motor de Reglas Heurístico (Fallback)**: Si no se proporciona una `GEMINI_API_KEY` o si hay un fallo de red con Google, el sistema cambia automáticamente de forma transparente a un motor de reglas local offline desarrollado en Python, asegurando que el usuario siga recibiendo asesoramiento contextual.

---

## 🛠️ Tecnologías utilizadas
- **Lenguaje**: Python 3.9+
- **Dashboard e Interfaz**: Streamlit
- **Visualización**: Plotly (Gráficos interactivos de temperatura y curvas de radiación)
- **Procesamiento de Datos**: Pandas (Manipulación de series temporales y estructuras tubulares)
- **Comunicaciones**: Requests (Peticiones HTTP REST a Open-Meteo)
- **Configuración**: python-dotenv (Gestión segura de variables de entorno)

---

## 📂 Estructura del Proyecto
```text
ecoweather-ai-advisor/
├── app.py                  # Archivo principal de la aplicación Streamlit
├── requirements.txt        # Dependencias del proyecto
├── README.md               # Documentación principal de la entrega
├── .gitignore              # Archivos excluidos de Git (credenciales y venv)
├── .env.example            # Ejemplo de configuración de variables de entorno
│
├── src/                    # Código fuente del módulo de lógica
│   ├── api_client.py       # Cliente de conexión con Open-Meteo (Clima y Aire)
│   ├── charts.py           # Generación de gráficos Plotly
│   ├── llm_advisor.py      # Integración con Gemini API y Motor de Reglas local
│   └── utils.py            # Limpieza de datos y funciones de soporte
│
├── docs/                   # Documentación académica del proyecto
│   ├── project-specification.md  # Especificaciones funcionales
│   ├── data-sources.md           # Detalle de APIs consumidas
│   ├── testing-report.md         # Informe de validación y casos de prueba
│   └── demo-video-script.md      # Guion y estructura del video demo
│
└── assets/
    └── logo.png            # Identidad gráfica corporativa
```

---

## ⚙️ Cómo ejecutar el proyecto en local

### 1. Prerrequisitos
Asegúrate de tener instalado **Python 3.9** o superior en tu sistema.

### 2. Clonar e ingresar al directorio
```bash
git clone https://github.com/manuelabonviedecisionlab/ecoweather-ai-advisor.git
cd ecoweather-ai-advisor
```

### 3. Configurar entorno virtual
- **Windows (PowerShell)**:
  ```powershell
  python -m venv venv
  .\venv\Scripts\activate
  ```
- **macOS / Linux**:
  ```bash
  python3 -m venv venv
  source venv/bin/activate
  ```

### 4. Instalar librerías
```bash
pip install -r requirements.txt
```

### 5. Configurar Clave de API
Crea un archivo `.env` en la raíz de esta carpeta:
```text
GEMINI_API_KEY=tu_clave_api_de_gemini
```
*(Si no configuras la clave, la app utilizará automáticamente el motor heurístico local sin interrumpir la experiencia).*

### 6. Iniciar la aplicación
```bash
streamlit run app.py
```

---

## ☁️ Cómo desplegarlo en Streamlit Cloud

1. Sube tu código a un repositorio público en GitHub.
2. Inicia sesión en **[Streamlit Share](https://share.streamlit.io/)** con tu cuenta de GitHub.
3. Haz clic en **"New app"** y selecciona:
   - **Repository**: `tu-usuario-github/ecoweather-ai-advisor`
   - **Branch**: `main`
   - **Main file path**: `app.py`
4. Despliega la configuración de variables de entorno:
   - En la esquina inferior derecha, ve a **Advanced Settings -> Secrets**.
   - Añade tu clave en formato TOML:
     ```toml
     GEMINI_API_KEY = "tu_clave_real_de_gemini"
     ```
5. Haz clic en **"Deploy!"**.

---

## 🔒 Seguridad de Credenciales
Este repositorio sigue buenas prácticas de seguridad:
- El archivo `.gitignore` excluye cualquier archivo `.env`, `.env.local` y los secretos de Streamlit `.streamlit/secrets.toml`.
- La clave `GEMINI_API_KEY` se lee dinámicamente mediante variables de entorno y no se expone en el código fuente.

---

## 👥 Autor
**Manuela Bonvie**  
*MBonvie DecisionLab*  
Entrega académica final — Fundamentos de Inteligencia Artificial
