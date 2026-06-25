#!/bin/bash
# =============================================================================
# EcoWeather AI Advisor — Smart Climate, Air Quality & Sustainability Assistant
# Copyright (c) 2026 Manuela Bonvie
# Licensed under the All rights reserved License. See LICENSE for details.
# Built with dbv-specs-ops · https://github.com/davidbuenov/dbv-specs-ops
# =============================================================================
echo "Deteniendo el proceso de Streamlit..."
pkill -f "streamlit run app.py"
echo "Servidor detenido."
