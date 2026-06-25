# =============================================================================
# EcoWeather AI Advisor — Smart Climate, Air Quality & Sustainability Assistant
# Copyright (c) 2026 Manuela Bonvie
# Licensed under the All rights reserved License. See LICENSE for details.
# Built with dbv-specs-ops · https://github.com/davidbuenov/dbv-specs-ops
# =============================================================================

# 🚶 Walkthrough & Manual de Entrega (Primera Fase)

Este documento detalla el estado del entregable para la **Primera Fase** del proyecto individual de evaluación.

---

## 🚀 1. Qué se ha construido

Se ha establecido la arquitectura limpia y la documentación inicial orientada por la metodología **Spec-Driven Development (SDD)**:
1.  **Directorio del Proyecto**: Carpeta `projects/ecoweather-ai-advisor/` totalmente autocontenida.
2.  **Documentación de Especificación**:
    *   `docs/SPECIFICATIONS.md`: Requisitos funcionales, no funcionales y diseño de la solución.
    *   `docs/data-sources.md`: Análisis y modelado de llamadas de la API de Open-Meteo.
    *   `docs/prompt-design.md`: Prompt de sistema e inyección del contexto cerrado.
3.  **Código Mínimo Funcional**:
    *   `app.py`: Interfaz básica en Streamlit con título y barra lateral configurados.
    *   `src/`: Módulos de Python inicializados con firmas de funciones base y firmas vacías preparadas para el desarrollo incremental.
4.  **Configuraciones de Seguridad**:
    *   `.gitignore`: Filtra de forma activa archivos temporales, entornos virtuales y claves.
    *   `.env.example`: Plantilla de credenciales segura para el evaluador.

---

## 📦 2. Cómo se ejecuta la aplicación

1.  Navegar a la carpeta del subproyecto:
    ```bash
    cd projects/ecoweather-ai-advisor/
    ```
2.  Crear e inicializar un entorno virtual de Python:
    ```bash
    python -m venv venv
    # Activar entorno:
    # Windows: .\venv\Scripts\activate
    # macOS/Linux: source venv/bin/activate
    ```
3.  Instalar las dependencias listadas en el fichero:
    ```bash
    pip install -r requirements.txt
    ```
4.  Ejecutar el servidor local de Streamlit:
    ```bash
    streamlit run app.py
    ```

---

## 🔒 3. Verificación de Seguridad y API Keys
*   No existe ninguna clave de API codificada de forma fija (hardcoded) en los archivos creados.
*   El archivo `.env` que almacenará el valor de `GEMINI_API_KEY` se encuentra debidamente excluido del control de versiones en el `.gitignore`.
