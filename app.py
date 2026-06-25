# =============================================================================
# EcoWeather AI Advisor — Smart Climate, Air Quality & Sustainability Assistant
# Copyright (c) 2026 Manuela Bonvie
# Licensed under the All rights reserved License. See LICENSE for details.
# Built with dbv-specs-ops · https://github.com/davidbuenov/dbv-specs-ops
# =============================================================================

import streamlit as st
import pandas as pd
import os
from src import api_client, charts, llm_advisor, utils

# Set page config
st.set_page_config(
    page_title="EcoWeather AI Advisor",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ----------------- Custom Styling -----------------
st.markdown("""
<style>
    .main-header {
        font-family: 'Outfit', sans-serif;
        color: #10B981;
        font-weight: 700;
        margin-bottom: 0px;
    }
    .sub-header {
        font-family: 'Inter', sans-serif;
        color: #4B5563;
        font-size: 1.15rem;
        margin-bottom: 25px;
    }
    .metric-card {
        background-color: #F3F4F6;
        border-radius: 8px;
        padding: 15px;
        text-align: center;
        border: 1px solid #E5E7EB;
    }
    .status-active {
        color: #059669;
        font-weight: bold;
    }
    .status-inactive {
        color: #D97706;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# ----------------- Sidebar Setup -----------------
st.sidebar.image("assets/logo.png", width=120)
st.sidebar.markdown("<h2 class='main-header'>EcoWeather AI</h2>", unsafe_allow_html=True)
st.sidebar.markdown("---")

# FR1: City Selection
st.sidebar.subheader("📍 Selección de Ciudad")
predefined_cities = ["Málaga", "Madrid", "Barcelona", "Valencia", "Sevilla", "Bilbao", "Marbella", "London", "Berlin"]
city_select = st.sidebar.selectbox("Elige una ciudad principal:", predefined_cities)

city_search = st.sidebar.text_input("🔍 O busca otra ciudad:", placeholder="Ej. Zaragoza, Vigo...")

selected_city = city_search.strip() if city_search.strip() else city_select

# Get Coordinates
with st.spinner("Buscando coordenadas..."):
    coord_info = api_client.get_coordinates(selected_city)
    lat = coord_info["latitude"]
    lon = coord_info["longitude"]
    resolved_name = coord_info["name"]
    country = coord_info["country"]

st.sidebar.markdown(f"**Coordenadas:**  \nLat: `{lat:.4f}` | Lon: `{lon:.4f}`")
st.sidebar.markdown(f"**Ubicación:** {resolved_name}, {country}")
st.sidebar.markdown("---")

# LLM Status Indicator
st.sidebar.subheader("🤖 Conexión de IA")
api_key = llm_advisor.get_gemini_api_key()
if api_key:
    st.sidebar.markdown("Estado: <span class='status-active'>🟢 Gemini Conectado</span>", unsafe_allow_html=True)
    st.sidebar.success("Modelo: `gemini-1.5-flash` activo para asesoramiento.")
else:
    st.sidebar.markdown("Estado: <span class='status-inactive'>🟡 Motor de Reglas Local (Offline)</span>", unsafe_allow_html=True)
    st.sidebar.info("Asesor local activo. Para conectar Gemini, configura la clave API en `.env` en la raíz del subproyecto.")

# ----------------- Fetch APIs Data -----------------
# 1. Weather Forecast
weather_failed = False
try:
    weather_raw = api_client.get_weather_forecast(lat, lon)
except Exception as e:
    weather_failed = True
    st.warning("⚠️ Error de conexión con Open-Meteo. Usando datos de clima locales simulados.")
    weather_raw = utils.get_mock_weather_data()

weather_cleaned = utils.clean_weather_data(weather_raw)

# 2. Air Quality
aqi_failed = False
try:
    air_quality_raw = api_client.get_air_quality(lat, lon)
except Exception as e:
    aqi_failed = True
    st.warning("⚠️ Error de conexión con la calidad de aire de Open-Meteo. Usando datos simulados.")
    air_quality_raw = utils.get_mock_air_quality_data()

# Process Air Quality metrics
hourly_aqi = air_quality_raw.get("hourly", {})
pm25_list = hourly_aqi.get("pm2_5", [])
no2_list = hourly_aqi.get("nitrogen_dioxide", [])
times_aqi = hourly_aqi.get("time", [])

pm25_current = pm25_list[0] if pm25_list else 8.0
no2_current = no2_list[0] if no2_list else 15.0
aqi_level = utils.calculate_aqi_level(pm25_current, no2_current)

# Build context dict for the Chatbot
context_data = {
    "ciudad": resolved_name,
    "pais": country,
    "coordenadas": {
        "latitud": lat,
        "longitud": lon
    },
    "tiempo_actual": {
        "temperature": weather_cleaned["current"]["temperature"],
        "wind_speed": weather_cleaned["current"]["wind_speed"],
        "humidity": int(weather_cleaned["hourly_df"]["relative_humidity"].iloc[0]) if not weather_cleaned["hourly_df"].empty else 50,
        "direct_radiation": float(weather_cleaned["hourly_df"]["direct_radiation"].iloc[0]) if not weather_cleaned["hourly_df"].empty else 0.0,
    },
    "calidad_aire_actual": {
        "pm2_5": pm25_current,
        "no2": no2_current,
        "aqi_level": aqi_level
    },
    "pronostico_semanal_diario": {
        "time": weather_cleaned["daily_df"]["date"].tolist() if not weather_cleaned["daily_df"].empty else [],
        "temp_max": weather_cleaned["daily_df"]["temp_max"].tolist() if not weather_cleaned["daily_df"].empty else [],
        "temp_min": weather_cleaned["daily_df"]["temp_min"].tolist() if not weather_cleaned["daily_df"].empty else [],
        "solar_radiation_sum": weather_cleaned["daily_df"]["solar_radiation_sum"].tolist() if not weather_cleaned["daily_df"].empty else [],
    }
}

# ----------------- Main Layout UI -----------------
st.markdown(f"<h1 class='main-header'>🌍 EcoWeather AI Advisor</h1>", unsafe_allow_html=True)
st.markdown(f"<p class='sub-header'>Monitoreo Climático Inteligente, Calidad del Aire y Sostenibilidad — <b>{resolved_name}, {country}</b></p>", unsafe_allow_html=True)

# Layout Tabs
tab1, tab2, tab3 = st.tabs(["🌤️ Clima y Radiación", "🍃 Calidad del Aire", "🤖 Asesor Inteligente (Chat)"])

with tab1:
    # KPI Grid for Climate
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown("<div class='metric-card'>🌡️ <b>Temperatura Actual</b><br><h3>{:.1f}°C</h3></div>".format(context_data["tiempo_actual"]["temperature"]), unsafe_allow_html=True)
    with col2:
        st.markdown("<div class='metric-card'>💨 <b>Viento</b><br><h3>{:.1f} km/h</h3></div>".format(context_data["tiempo_actual"]["wind_speed"]), unsafe_allow_html=True)
    with col3:
        st.markdown("<div class='metric-card'>💧 <b>Humedad Relativa</b><br><h3>{}%</h3></div>".format(context_data["tiempo_actual"]["humidity"]), unsafe_allow_html=True)
    with col4:
        st.markdown("<div class='metric-card'>☀️ <b>Radiación Solar Directa</b><br><h3>{:.0f} W/m²</h3></div>".format(context_data["tiempo_actual"]["direct_radiation"]), unsafe_allow_html=True)
    
    st.markdown("### 📊 Gráficos de Pronóstico Climático")
    col_chart1, col_chart2 = st.columns(2)
    with col_chart1:
        fig_temp = charts.plot_hourly_temperature(weather_cleaned["hourly_df"])
        st.plotly_chart(fig_temp, use_container_width=True)
    with col_chart2:
        fig_solar = charts.plot_solar_radiation(weather_cleaned["hourly_df"])
        st.plotly_chart(fig_solar, use_container_width=True)

with tab2:
    # KPI Grid for Air Quality
    col_aqi1, col_aqi2, col_aqi3 = st.columns(3)
    with col_aqi1:
        st.markdown("<div class='metric-card'>💨 <b>PM2.5 (Partículas finas)</b><br><h3>{:.1f} µg/m³</h3></div>".format(pm25_current), unsafe_allow_html=True)
    with col_aqi2:
        st.markdown("<div class='metric-card'>🚗 <b>Dióxido de Nitrógeno (NO₂)</b><br><h3>{:.1f} µg/m³</h3></div>".format(no2_current), unsafe_allow_html=True)
    with col_aqi3:
        # Style color of AQI level
        color = "#10B981" # Green
        if aqi_level == "Moderado":
            color = "#F59E0B" # Yellow
        elif aqi_level in ["Deficiente", "Muy Deficiente"]:
            color = "#EF4444" # Red
        st.markdown("<div class='metric-card'>🍃 <b>Índice Calidad del Aire</b><br><h3 style='color: {}'>{}</h3></div>".format(color, aqi_level), unsafe_allow_html=True)
        
    st.markdown("### 📢 Alertas y Estado de Salud")
    if aqi_level in ["Excelente", "Bueno"]:
        st.success("✅ **Calidad del Aire Saludable:** Es seguro ventilar el hogar y realizar actividades deportivas al aire libre sin restricciones.")
    elif aqi_level == "Moderado":
        st.warning("⚠️ **Calidad del Aire Moderada:** Los niveles son aceptables, pero las personas extremadamente sensibles al asma o alergias deben monitorizar la aparición de fatiga o molestias leves.")
    else:
        st.error("🚨 **Calidad del Aire Deficiente:** Se recomienda a los grupos vulnerables (niños, ancianos, personas asmáticas) reducir los esfuerzos prolongados en el exterior y mantener cerradas ventanas y ventilaciones directas.")
        
    st.markdown("### 📊 Evolución de Contaminantes Atmosféricos")
    if times_aqi:
        aqi_df = pd.DataFrame({
            "time": pd.to_datetime(times_aqi),
            "pm2_5": pm25_list,
            "nitrogen_dioxide": no2_list
        })
        fig_aqi = charts.plot_air_quality(aqi_df)
        st.plotly_chart(fig_aqi, use_container_width=True)
    else:
        st.info("No hay datos de evolución temporal de calidad de aire disponibles.")

with tab3:
    st.subheader("🤖 EcoWeather AI Assistant")
    st.markdown("Haz preguntas cruzadas sobre los datos del tiempo, la calidad del aire o consejos ecológicos en base a las métricas actuales.")
    
    # Initialize session state chat
    if "messages" not in st.session_state:
        st.session_state.messages = []
        
    # Render chat messages
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            
    # Quick Action suggestion prompts
    st.markdown("**💡 Sugerencias Rápidas de Consulta:**")
    col_sug1, col_sug2 = st.columns(2)
    col_sug3, col_sug4 = st.columns(2)
    
    sug_solar = col_sug1.button("☀️ ¿Es hoy buen día para usar la energía solar?")
    sug_health = col_sug2.button("🫁 ¿Tengo riesgos de salud o asma con este aire?")
    sug_car = col_sug3.button("⚡ ¿Cuándo me conviene cargar la batería de mi coche eléctrico?")
    sug_summary = col_sug4.button("🌿 Resumen ecológico y de sostenibilidad semanal")
    
    triggered_query = None
    if sug_solar:
        triggered_query = "¿Es hoy buen día para usar la energía solar?"
    elif sug_health:
        triggered_query = "¿Tengo riesgos de salud o asma con este aire?"
    elif sug_car:
        triggered_query = "¿Cuándo me conviene cargar la batería de mi coche eléctrico?"
    elif sug_summary:
        triggered_query = "Resumen ecológico y de sostenibilidad semanal"
        
    # Input chat
    user_query = st.chat_input("Pregúntame sobre el tiempo, radiación o calidad del aire de hoy...")
    
    # Process inputs
    final_query = triggered_query if triggered_query else user_query
    
    if final_query:
        # Render user message
        with st.chat_message("user"):
            st.markdown(final_query)
        st.session_state.messages.append({"role": "user", "content": final_query})
        
        # Generate and render response
        with st.spinner("Pensando respuesta de asesor..."):
            ai_response = llm_advisor.generate_advisor_response(final_query, context_data)
            
        with st.chat_message("assistant"):
            st.markdown(ai_response)
        st.session_state.messages.append({"role": "assistant", "content": ai_response})

