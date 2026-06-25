# =============================================================================
# EcoWeather AI Advisor — Smart Climate, Air Quality & Sustainability Assistant
# Copyright (c) 2026 Manuela Bonvie
# Licensed under the All rights reserved License. See LICENSE for details.
# Built with dbv-specs-ops · https://github.com/davidbuenov/dbv-specs-ops
# =============================================================================

from typing import Dict, Any, Optional

def get_gemini_api_key() -> Optional[str]:
    """
    Obtiene de forma segura la clave API de Gemini desde las variables de entorno.
    """
    # TODO: Implementar lectura con python-dotenv
    return None

def generate_advisor_response(query: str, context_data: Dict[str, Any]) -> str:
    """
    Genera el asesoramiento climático/energético/salud cruzando los datos reales
    con el modelo Gemini. Si la API Key no está configurada, utiliza el motor de reglas.
    """
    # TODO: Implementar llamada a Gemini 1.5 y motor de fallback local
    return "La IA no está configurada. Revisa la variable GEMINI_API_KEY."
