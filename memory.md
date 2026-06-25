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

## ADR-007 — Offline Local Heuristics Fallback

**Decision:** Implement a robust offline local rules engine inside `llm_advisor.py` with Spanish text accent normalization.
**Reason:** Ensures the application is fully evaluable and returns intelligent, structured answers even if the evaluator does not configure a Gemini API key or has connection limits.
**Status:** Accepted.

## ADR-008 — Graceful API Degradation

**Decision:** Catch weather and air quality endpoint failures and serve mock diurnal cycles.
**Reason:** Prevents crashes and allows charts to load and remain interactive during API maintenance or network downtime.
**Status:** Accepted.

---

## Resolved Blockers

* **Gemini API key must be configured locally**: Solved by using `python-dotenv` and adding the local rules engine as a fallback.
* **Exact Open-Meteo endpoints must be tested**: Fully tested, unit tests pass.
* **City geocoding must be validated**: Verified with searches for both valid, invalid, and partial city names.

## Final Decisions

* **Default City**: Madrid is the baseline fallback city.
* **Chart Layout**: Hourly temperature curve (PlotlyScatter shape spline), solar direct radiation area chart, and pollutant scatter timelines are shown in separate tabs.
* **Demo Questions**: Integrated 4 click-to-trigger buttons matching the evaluation guidelines.
