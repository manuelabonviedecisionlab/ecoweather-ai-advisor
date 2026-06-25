# =============================================================================
# EcoWeather AI Advisor — Smart Climate, Air Quality & Sustainability Assistant
# Copyright (c) 2026 Manuela Bonvie
# Licensed under the All rights reserved License. See LICENSE for details.
# Built with dbv-specs-ops · https://github.com/davidbuenov/dbv-specs-ops
# =============================================================================

# memory.md

# EcoWeather AI Advisor — Architecture Decision Record

## ADR-001 — Project Topic

**Decision:** Use the EcoWeather & Air Quality Advisor case.
**Reason:** It is the recommended option in the assignment and provides clear social and business value through climate, air quality and sustainability recommendations.
**Status:** Accepted.

## ADR-002 — Public API

**Decision:** Use Open-Meteo API.
**Reason:** It is public, free for basic use and does not require an API key for the core weather data. It provides weather, air quality and solar radiation data.
**Status:** Accepted.

## ADR-003 — Interface Framework

**Decision:** Use Streamlit.
**Reason:** Streamlit enables rapid prototyping of dashboards and chat interfaces with Python, which is appropriate for a business-oriented profile and allows focus on product logic, prompt design and validation.
**Status:** Accepted.

## ADR-004 — LLM Provider

**Decision:** Use Gemini API as the LLM provider.
**Reason:** Gemini can be integrated through an API key and used to generate contextual recommendations based on structured API data.
**Status:** Accepted.

## ADR-005 — Security

**Decision:** Store API keys in a local `.env` file and provide `.env.example` without real keys.
**Reason:** The assignment penalizes exposed API keys in GitHub. Environment variables reduce the risk of accidental exposure.
**Status:** Accepted.

## ADR-006 — Prompt Grounding

**Decision:** The chatbot must answer only using the Open-Meteo data injected into the prompt.
**Reason:** This reduces hallucinations and aligns with the assignment requirement that the LLM must respond based on real API data.
**Status:** Accepted.

## Current Blockers

* Gemini API key must be configured locally.
* Exact Open-Meteo endpoints must be tested.
* City geocoding must be validated.

## Next Decisions

* Decide default city.
* Decide chart layout.
* Decide final demo questions.
* Decide whether to include downloadable report.
