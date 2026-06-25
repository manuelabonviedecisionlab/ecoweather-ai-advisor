# =============================================================================
# EcoWeather AI Advisor — Smart Climate, Air Quality & Sustainability Assistant
# Copyright (c) 2026 Manuela Bonvie
# Licensed under the All rights reserved License. See LICENSE for details.
# Built with dbv-specs-ops · https://github.com/davidbuenov/dbv-specs-ops
# =============================================================================

import plotly.graph_objects as go
import pandas as pd

def plot_hourly_temperature(hourly_data: pd.DataFrame) -> go.Figure:
    """
    Generates an interactive temperature line chart with a smooth curve,
    curated colors (emerald/climate blue), and custom grid layout.
    """
    fig = go.Figure()
    
    if hourly_data.empty:
        return fig
        
    # We display the first 48 hours for readability in hourly views, or the entire data.
    # Let's show the first 72 hours (3 days) of forecast.
    plot_df = hourly_data.head(72)
    
    # Temperature Line
    fig.add_trace(go.Scatter(
        x=plot_df["time"],
        y=plot_df["temperature"],
        mode="lines+markers",
        name="Temperatura (°C)",
        line=dict(color="#10B981", width=3, shape="spline"),
        marker=dict(size=6, color="#059669"),
        hovertemplate="%{x}<br>Temperatura: <b>%{y:.1f}°C</b><extra></extra>"
    ))
    
    fig.update_layout(
        title=dict(text="Variación de Temperatura (Próximas 72h)", font=dict(size=16, color="#111827")),
        xaxis=dict(gridcolor="#E5E7EB", showgrid=True),
        yaxis=dict(title="Temperatura (°C)", gridcolor="#E5E7EB", showgrid=True),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=40, r=40, t=50, b=40),
        hovermode="x unified",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    
    return fig

def plot_air_quality(aqi_data: pd.DataFrame) -> go.Figure:
    """
    Generates an interactive air quality chart showing PM2.5 and NO2 levels.
    """
    fig = go.Figure()
    
    if aqi_data.empty:
        return fig
        
    # Plotting first 72 hours of air quality forecast
    plot_df = aqi_data.head(72)
    
    # PM2.5
    fig.add_trace(go.Scatter(
        x=plot_df["time"],
        y=plot_df["pm2_5"],
        mode="lines",
        name="PM2.5 (Partículas finas)",
        line=dict(color="#3B82F6", width=2.5),
        hovertemplate="PM2.5: <b>%{y:.1f} µg/m³</b><extra></extra>"
    ))
    
    # NO2
    fig.add_trace(go.Scatter(
        x=plot_df["time"],
        y=plot_df["nitrogen_dioxide"],
        mode="lines",
        name="NO₂ (Dióxido de Nitrógeno)",
        line=dict(color="#F59E0B", width=2.5),
        hovertemplate="NO₂: <b>%{y:.1f} µg/m³</b><extra></extra>"
    ))
    
    # European AQI threshold references
    fig.update_layout(
        title=dict(text="Evolución de Contaminantes Atmosféricos (72h)", font=dict(size=16, color="#111827")),
        xaxis=dict(gridcolor="#E5E7EB", showgrid=True),
        yaxis=dict(title="Concentración (µg/m³)", gridcolor="#E5E7EB", showgrid=True),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=40, r=40, t=50, b=40),
        hovermode="x unified",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    
    return fig

def plot_solar_radiation(solar_data: pd.DataFrame) -> go.Figure:
    """
    Generates an interactive solar radiation area/bar chart.
    """
    fig = go.Figure()
    
    if solar_data.empty:
        return fig
        
    # We display hourly direct radiation for the next 72 hours
    plot_df = solar_data.head(72)
    
    fig.add_trace(go.Scatter(
        x=plot_df["time"],
        y=plot_df["direct_radiation"],
        mode="lines",
        fill="tozeroy",
        name="Radiación Directa (W/m²)",
        line=dict(color="#FBBF24", width=2),
        fillcolor="rgba(251, 191, 36, 0.2)",
        hovertemplate="Radiación: <b>%{y:.0f} W/m²</b><extra></extra>"
    ))
    
    fig.update_layout(
        title=dict(text="Potencial de Radiación Solar Directa (72h)", font=dict(size=16, color="#111827")),
        xaxis=dict(gridcolor="#E5E7EB", showgrid=True),
        yaxis=dict(title="Radiación (W/m²)", gridcolor="#E5E7EB", showgrid=True),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=40, r=40, t=50, b=40),
        hovermode="x unified",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    
    return fig

