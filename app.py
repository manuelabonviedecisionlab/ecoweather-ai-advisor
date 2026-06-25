# =============================================================================
# EcoWeather AI Advisor — Smart Climate, Air Quality & Sustainability Assistant
# Copyright (c) 2026 Manuela Bonvie
# Licensed under the All rights reserved License. See LICENSE for details.
# Built with dbv-specs-ops · https://github.com/davidbuenov/dbv-specs-ops
# =============================================================================

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import os

from src.api_client import fetch_and_clean_data
from src.llm_advisor import get_ai_recommendation, has_valid_llm

# Page config
st.set_page_config(
    page_title="EcoWeather AI Advisor",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Premium Styling
st.markdown("""
    <style>
        /* General layout customisations */
        .main {
            background-color: #f8fafc;
            color: #1e293b;
            font-family: 'Inter', -apple-system, sans-serif;
        }
        
        /* Metric cards styling */
        div[data-testid="stMetric"] {
            background-color: #ffffff;
            border: 1px solid #e2e8f0;
            padding: 16px 20px;
            border-radius: 12px;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05), 0 2px 4px -1px rgba(0, 0, 0, 0.03);
            transition: transform 0.2s, box-shadow 0.2s;
        }
        div[data-testid="stMetric"]:hover {
            transform: translateY(-2px);
            box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.08), 0 4px 6px -2px rgba(0, 0, 0, 0.04);
            border-color: #cbd5e1;
        }
        
        /* Header badge styling */
        .title-badge {
            background: linear-gradient(135deg, #10b981 0%, #06b6d4 100%);
            color: white;
            padding: 4px 12px;
            border-radius: 9999px;
            font-size: 0.8rem;
            font-weight: 600;
            display: inline-block;
            margin-bottom: 8px;
        }
        
        /* Warning banner custom styling */
        .api-warning {
            background-color: #fef3c7;
            border-left: 4px solid #d97706;
            color: #92400e;
            padding: 12px;
            border-radius: 6px;
            margin-bottom: 15px;
            font-size: 0.9rem;
        }
    </style>
""", unsafe_allow_html=True)

# Application Header
st.markdown('<div class="title-badge">EVALUACIÓN: FUNDAMENTOS DE IA</div>', unsafe_allow_html=True)
st.title("🌍 EcoWeather AI Advisor")
st.subheader("Smart Climate, Air Quality & Sustainability Assistant")

# Initialize Chat History
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar configuration
st.sidebar.image("https://img.icons8.com/color/96/environmental-protection.png", width=80)
st.sidebar.header("Configuración de Consulta")

# City selection
cities = ["Madrid", "Barcelona", "Valencia", "Sevilla", "Bilbao"]
selected_city = st.sidebar.selectbox("Selecciona una ciudad:", cities)

# Country display (locked to Spain)
st.sidebar.text_input("País de consulta:", value="España", disabled=True)

# Analysis Mode Selector
analysis_types = [
    "Resumen Ejecutivo",
    "Clima",
    "Calidad del aire",
    "Radiación solar",
    "Recomendación energética",
    "Recomendación de salud"
]
selected_analysis = st.sidebar.selectbox("Tipo de análisis focalizado:", analysis_types)

# Suggestion commands in Sidebar
st.sidebar.markdown("---")
st.sidebar.markdown("💡 **Preguntas recomendadas para el Chatbot:**")
quick_queries = [
    "¿Es buen día para usar paneles solares?",
    "¿Qué precauciones debería tomar una persona con asma?",
    "¿Qué día es mejor para cargar un vehículo eléctrico?",
    "Hazme un resumen ejecutivo de sostenibilidad para esta semana.",
    "¿Qué riesgos climáticos hay esta semana?"
]
for query in quick_queries:
    if st.sidebar.button(query, key=query):
        # Insert user message
        st.session_state.messages.append({"role": "user", "content": query})
        # Trigger page rerun to handle prompt input automatically
        st.rerun()

# -----------------
# 1. Fetching Data
# -----------------
with st.spinner(f"Cargando datos climáticos en tiempo real para {selected_city}..."):
    data = fetch_and_clean_data(selected_city)

# API Status / Error handling warning banner
if not data.get("success", True):
    st.warning(
        f"⚠️ **Error en API Open-Meteo**: No se pudieron recuperar datos climáticos reales en este momento ({data.get('error_message')}). "
        f"Mostrando datos simulados estructurados para la evaluación."
    )

# Cleaned data maps
current = data.get("current", {})
daily = data.get("daily", {})
hourly = data.get("hourly", {})

# Qualify Air Quality AQI Index
aqi = current.get("aqi")
aqi_qualitative = "Excelente"
aqi_color = "green"
if aqi is not None:
    if aqi <= 20:
        aqi_qualitative = "Excelente"
    elif aqi <= 40:
        aqi_qualitative = "Bueno"
        aqi_color = "green"
    elif aqi <= 60:
        aqi_qualitative = "Moderado"
        aqi_color = "orange"
    elif aqi <= 80:
        aqi_qualitative = "Deficiente"
        aqi_color = "red"
    else:
        aqi_qualitative = "Muy Deficiente"
        aqi_color = "purple"
else:
    aqi_qualitative = "Sin datos"

# Calculate daily limits
week_max_temp = max(daily.get("temp_max", [current.get("temperature", 20)]))
week_min_temp = min(daily.get("temp_min", [current.get("temperature", 15)]))

# -----------------
# 2. Main KPI Dashboard Grid
# -----------------
st.markdown("### 📊 Panel de Control y KPIs actualizados")
col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric(
        label="Temperatura Actual",
        value=f"{current.get('temperature', '--')} °C",
        delta=f"Min: {week_min_temp}°C | Max: {week_max_temp}°C"
    )

with col2:
    st.metric(
        label="Viento / Humedad",
        value=f"{current.get('wind_speed', '--')} km/h",
        delta=f"Humedad: {current.get('humidity', '--')}%"
    )

with col3:
    st.metric(
        label="Calidad del Aire (AQI)",
        value=f"AQI {aqi if aqi is not None else '--'}",
        delta=f"Estado: {aqi_qualitative}"
    )

with col4:
    pm25 = current.get("pm2_5", 0.0)
    no2 = current.get("no2", 0.0)
    st.metric(
        label="Contaminantes Clave",
        value=f"PM2.5: {pm25 if pm25 is not None else '--'} µg/m³",
        delta=f"NO₂: {no2 if no2 is not None else '--'} µg/m³"
    )

with col5:
    st.metric(
        label="Radiación Solar Activa",
        value=f"{current.get('direct_radiation', '--')} W/m²",
        delta="Generación Activa" if current.get('direct_radiation', 0) > 50 else "Generación Inactiva"
    )

st.markdown("---")

# -----------------
# 3. Dynamic Tabs / Graphical Sections based on Sidebar Selectors
# -----------------
# We dynamically present contents according to the selector value
st.markdown(f"### 🔍 Foco de Análisis: {selected_analysis}")

if selected_analysis == "Resumen Ejecutivo":
    # Multi-card layout for Executive Summary
    eco_col1, eco_col2 = st.columns(2)
    
    with eco_col1:
        st.markdown("#### 🌿 Estado de Sostenibilidad y Medio Ambiente")
        st.markdown(
            f"Actualmente, la ciudad de **{selected_city}** presenta una calidad del aire **{aqi_qualitative}** con un "
            f"índice de contaminación AQI europeo de **{aqi if aqi is not None else '--'}**."
        )
        
        # Build simple recommendation text
        if pm25 > 15 or no2 > 40:
            st.warning("⚠️ **Vigilancia Ambiental**: Se detectan niveles ligeramente elevados de micropartículas o gases nocivos. Personas con sensibilidad respiratoria deben tomar precauciones.")
        else:
            st.success("✅ **Atmósfera Limpia**: El entorno ambiental se encuentra en límites saludables óptimos para actividades al exterior.")
            
        st.markdown("#### ⚡ Potencial de Autoconsumo Solar")
        avg_radiation = sum(daily.get("solar_radiation_sum", [0])) / len(daily.get("solar_radiation_sum", [1]))
        st.markdown(f"El promedio de radiación solar acumulada diaria es de **{avg_radiation:.1f} MJ/m²**.")
        if avg_radiation > 18:
            st.info("☀️ **Excelente potencial solar**: Condiciones ideales para cargar acumuladores y operar sistemas de paneles solares fotovoltaicos a pleno rendimiento.")
        else:
            st.info("⛅ **Potencial solar moderado**: Generación estable pero con picos reducidos por nubosidad o estacionalidad.")
            
    with eco_col2:
        st.markdown("#### 📈 Comparativa de Previsión de Temperaturas (7 días)")
        # Plotly chart: Max vs Min weekly comparison
        df_daily = pd.DataFrame({
            "Día": daily.get("time", []),
            "Temp Máx (°C)": daily.get("temp_max", []),
            "Temp Mín (°C)": daily.get("temp_min", [])
        })
        if not df_daily.empty:
            fig_temp = px.line(
                df_daily, x="Día", y=["Temp Máx (°C)", "Temp Mín (°C)"],
                labels={"value": "Temperatura (°C)", "variable": "Línea"},
                color_discrete_sequence=["#ef4444", "#3b82f6"],
                markers=True
            )
            fig_temp.update_layout(
                margin=dict(l=20, r=20, t=10, b=20),
                legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
                plot_bgcolor="rgba(0,0,0,0)",
                paper_bgcolor="rgba(0,0,0,0)"
            )
            st.plotly_chart(fig_temp, use_container_width=True)

elif selected_analysis == "Clima":
    clim_col1, clim_col2 = st.columns([2, 1])
    with clim_col1:
        st.markdown("#### 🌡️ Variación Horaria de Temperatura (Próximas 24 Horas)")
        # Plotly hourly temperature graph
        hours_24 = hourly.get("time", [])[:24]
        temps_24 = hourly.get("temperature", [])[:24]
        # Clean datetime labels for readability
        hours_labels = [datetime.strptime(t, "%Y-%m-%dT%H:%M").strftime("%H:%M") for t in hours_24]
        
        df_hourly_temp = pd.DataFrame({
            "Hora": hours_labels,
            "Temperatura (°C)": temps_24
        })
        
        fig_hourly = px.area(
            df_hourly_temp, x="Hora", y="Temperatura (°C)",
            color_discrete_sequence=["#3b82f6"],
            markers=True
        )
        fig_hourly.update_layout(
            margin=dict(l=20, r=20, t=10, b=20),
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)"
        )
        st.plotly_chart(fig_hourly, use_container_width=True)
        
    with clim_col2:
        st.markdown("#### 💨 Condiciones de Viento")
        st.write(f"Velocidad actual: **{current.get('wind_speed')} km/h**")
        st.write(f"Dirección: **{current.get('wind_direction')}°**")
        
        # Wind speeds hourly plot
        df_wind = pd.DataFrame({
            "Hora": hours_labels,
            "Velocidad (km/h)": hourly.get("wind_speed", [])[:24]
        })
        fig_wind = px.bar(
            df_wind, x="Hora", y="Velocidad (km/h)",
            color_discrete_sequence=["#64748b"]
        )
        fig_wind.update_layout(
            margin=dict(l=20, r=20, t=10, b=20),
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)"
        )
        st.plotly_chart(fig_wind, use_container_width=True)

elif selected_analysis == "Calidad del aire":
    aqi_col1, aqi_col2 = st.columns(2)
    with aqi_col1:
        st.markdown("#### 😷 Índice de Calidad del Aire (AQI Europeo) por Horas")
        hours_24 = hourly.get("time", [])[:24]
        hours_labels = [datetime.strptime(t, "%Y-%m-%dT%H:%M").strftime("%H:%M") for t in hours_24]
        
        df_aqi = pd.DataFrame({
            "Hora": hours_labels,
            "AQI": hourly.get("aqi", [])[:24]
        })
        fig_aqi = px.line(
            df_aqi, x="Hora", y="AQI",
            color_discrete_sequence=["#8b5cf6"],
            markers=True
        )
        fig_aqi.update_layout(
            margin=dict(l=20, r=20, t=10, b=20),
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)"
        )
        st.plotly_chart(fig_aqi, use_container_width=True)
        
    with aqi_col2:
        st.markdown("#### 🌫️ Concentración de Contaminantes (PM2.5 / NO2)")
        df_pollutants = pd.DataFrame({
            "Hora": hours_labels,
            "PM2.5 (µg/m³)": hourly.get("pm2_5", [])[:24],
            "NO2 (µg/m³)": hourly.get("no2", [])[:24]
        })
        fig_pol = px.line(
            df_pollutants, x="Hora", y=["PM2.5 (µg/m³)", "NO2 (µg/m³)"],
            color_discrete_sequence=["#10b981", "#f59e0b"],
            markers=True
        )
        fig_pol.update_layout(
            margin=dict(l=20, r=20, t=10, b=20),
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
        )
        st.plotly_chart(fig_pol, use_container_width=True)

elif selected_analysis == "Radiación solar":
    rad_col1, rad_col2 = st.columns([2, 1])
    with rad_col1:
        st.markdown("#### ☀️ Previsión de Radiación Solar Directa por Horas (W/m²)")
        hours_24 = hourly.get("time", [])[:24]
        hours_labels = [datetime.strptime(t, "%Y-%m-%dT%H:%M").strftime("%H:%M") for t in hours_24]
        
        df_rad = pd.DataFrame({
            "Hora": hours_labels,
            "Radiación Directa (W/m²)": hourly.get("direct_radiation", [])[:24]
        })
        fig_rad = px.area(
            df_rad, x="Hora", y="Radiación Directa (W/m²)",
            color_discrete_sequence=["#eab308"]
        )
        fig_rad.update_layout(
            margin=dict(l=20, r=20, t=10, b=20),
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)"
        )
        st.plotly_chart(fig_rad, use_container_width=True)
        
    with rad_col2:
        st.markdown("#### 📊 Radiación Acumulada Diaria (MJ/m²)")
        df_daily_rad = pd.DataFrame({
            "Día": daily.get("time", []),
            "Radiación Acumulada": daily.get("solar_radiation_sum", [])
        })
        fig_daily_rad = px.bar(
            df_daily_rad, x="Día", y="Radiación Acumulada",
            color_discrete_sequence=["#f59e0b"]
        )
        fig_daily_rad.update_layout(
            margin=dict(l=20, r=20, t=10, b=20),
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)"
        )
        st.plotly_chart(fig_daily_rad, use_container_width=True)

elif selected_analysis == "Recomendación energética":
    st.markdown("#### ⚡ Análisis de Eficiencia Energética Local")
    rec_col1, rec_col2 = st.columns(2)
    
    with rec_col1:
        st.markdown("##### 🔌 Carga de Vehículos Eléctricos (VE)")
        # Calculate best time based on highest solar radiation or lowest grid load
        best_hour_idx = hourly.get("direct_radiation", []).index(max(hourly.get("direct_radiation", [0])[:24]))
        best_time = hourly.get("time", [])[best_hour_idx]
        best_time_formatted = datetime.strptime(best_time, "%Y-%m-%dT%H:%M").strftime("%H:%M")
        
        st.info(
            f"El pico de radiación solar para hoy será a las **{best_time_formatted}** con **{max(hourly.get('direct_radiation', [0])[:24])} W/m²**. "
            f"Se recomienda programar la carga de tu vehículo eléctrico en esta franja horaria para maximizar el uso "
            f"de energía fotovoltaica autogenerada y aliviar la red eléctrica general."
        )
        
    with rec_col2:
        st.markdown("##### ☀️ Operabilidad Fotovoltaica")
        avg_solar = sum(daily.get("solar_radiation_sum", [0])) / len(daily.get("solar_radiation_sum", [1]))
        if avg_solar > 18.0:
            st.success(
                f"**Potencial Alto** ({avg_solar:.1f} MJ/m² diarios): Las condiciones solares permiten el pleno funcionamiento de "
                f"acumuladores y electrodomésticos de alta demanda (calefacción, aire acondicionado) utilizando solo energía limpia."
            )
        else:
            st.warning(
                f"**Potencial Moderado/Bajo** ({avg_solar:.1f} MJ/m² diarios): Recomendamos optimizar el consumo eléctrico, "
                f"derivando tareas secundarias a tarifas nocturnas."
            )

elif selected_analysis == "Recomendación de salud":
    st.markdown("#### 🏥 Recomendaciones Sanitarias y Actividad Física")
    salud_col1, salud_col2 = st.columns(2)
    
    with salud_col1:
        st.markdown("##### 🫁 Prevención Respiratoria (Asma e Alergias)")
        if pm25 > 15 or no2 > 40:
            st.error(
                f"**Alerta Moderada**: Los niveles actuales en {selected_city} (PM2.5: {pm25} µg/m³, NO2: {no2} µg/m³) "
                f"pueden causar molestias leves en personas sensibles o con asma crónico. Se sugiere evitar ejercicios intensos "
                f"al aire libre a últimas horas de la tarde."
            )
        else:
            st.success(
                f"**Nivel de Riesgo Bajo**: Los niveles de contaminación (PM2.5: {pm25} µg/m³) son seguros. "
                f"No se prevén riesgos para personas con asma al aire libre."
            )
            
    with salud_col2:
        st.markdown("##### 🏃 Deporte y Actividades al Aire Libre")
        current_temp = current.get("temperature", 20)
        if current_temp > 32:
            st.warning(
                f"**Precaución por calor**: Con {current_temp}°C, realiza actividades físicas en interiores climatizados "
                f"o en horas frescas de la mañana o la noche. Mantén una hidratación constante."
            )
        elif current_temp < 6:
            st.warning(
                f"**Precaución por frío**: Abrígate bien para realizar actividades exteriores para evitar hipotermias y "
                f"lesiones musculares rápidas."
            )
        else:
            st.success(
                f"**Condiciones Confortables**: Con {current_temp}°C y viento calmado, las condiciones son perfectas para "
                f"actividades recreativas al aire libre."
            )

st.markdown("---")

# -----------------
# 4. Chatbot IA Section
# -----------------
st.markdown("### 🤖 Asistente de IA EcoWeather Advisor")

# Display warning banner if LLM is not configured via API key
if not has_valid_llm():
    st.markdown(
        '<div class="api-warning">⚠️ <b>La IA no está configurada.</b> Revisa la variable <code>GEMINI_API_KEY</code>. '
        'La aplicación continuará funcionando y el chatbot responderá utilizando un motor local basado en reglas.</div>',
        unsafe_allow_html=True
    )

# Render Chat History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Handle prompt input
if user_prompt := st.chat_input("Pregúntame sobre el clima, sostenibilidad o radiación solar..."):
    # Display user message
    with st.chat_message("user"):
        st.markdown(user_prompt)
    st.session_state.messages.append({"role": "user", "content": user_prompt})
    
    # Generate response
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        with st.spinner("EcoWeather Advisor analizando datos..."):
            response = get_ai_recommendation(user_prompt, data)
        message_placeholder.markdown(response)
        
    st.session_state.messages.append({"role": "assistant", "content": response})
