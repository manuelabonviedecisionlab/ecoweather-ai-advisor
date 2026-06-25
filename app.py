# =============================================================================
# EcoWeather AI Advisor — Smart Climate, Air Quality & Sustainability Assistant
# Copyright (c) 2026 Manuela Bonvie
# Licensed under the All rights reserved License. See LICENSE for details.
# Built with dbv-specs-ops · https://github.com/davidbuenov/dbv-specs-ops
# =============================================================================

import streamlit as st

st.set_page_config(
    page_title="EcoWeather AI Advisor",
    page_icon="🌍",
    layout="wide"
)

st.title("🌍 EcoWeather AI Advisor")
st.subheader("Smart Climate, Air Quality & Sustainability Assistant")

st.markdown("""
### Bienvenidos a EcoWeather AI Advisor (Primera Fase)

Esta es una versión mínima funcional que establece la estructura limpia del proyecto y la base técnica para la integración posterior:
- **API Pública**: Conexión planificada con Open-Meteo.
- **Inteligencia Artificial**: Asistente integrado con Gemini API (con fallbacks offline).
- **Dashboard Visual**: Gráficos interactivos de Plotly.

Utilice la barra lateral para ver la información de configuración.
""")

st.sidebar.header("EcoWeather Configuración")
st.sidebar.write("Estado: Inicializado")
st.sidebar.selectbox("Seleccionar Ciudad:", ["Madrid", "Barcelona", "Valencia", "Sevilla", "Bilbao"])
