# EcoWeather AI Advisor

## Description

**EcoWeather AI Advisor** is a Streamlit-based application designed to combine live weather, solar radiation, and air quality metrics from the public Open-Meteo API with the reasoning capabilities of Gemini LLM. The AI acts as a sustainability, health, and energy assistant, advising users strictly based on live local metrics.

This project is built following the **Spec-Driven Development (SDD)** methodology as part of the academic evaluation for the "Fundamentos de Inteligencia Artificial" module.

---

## Features (Planned & Baseline)

* **Weather Dashboard**: Real-time widgets displaying current and weekly temperature extremes, relative humidity, and wind speeds.
* **Air Quality Index**: Tracking of PM2.5 and NO2 concentrations with alert classifications.
* **Solar Potential Monitor**: Visualization of direct solar radiation and solar daily accumulation metrics.
* **AI Sustainability Chatbot**: LLM assistant that offers health and energy recommendations strictly constrained to API weather context.
* **API Offline Fallbacks**: Safe fallback static coordinate databases for Madrid, Barcelona, Valencia, Seville, and Bilbao, alongside offline rule-based advisor logic.
* **Environment Security**: Strict decoupling of API credentials from the repository control history.

---

## Technologies

* **Python** (version 3.9+)
* **Streamlit** (UI and layout engine)
* **Open-Meteo API** (Public Geocoding, Forecast & Air Quality APIs)
* **Gemini API** (google-generativeai model adapter)
* **Plotly & Pandas** (Data cleaning and interactive figures)
* **Requests & python-dotenv** (API calls and environment configuration)

---

## Installation

1. Navigate to the project root directory:
   ```bash
   cd projects/ecoweather-ai-advisor/
   ```

2. Create a local Python virtual environment:
   ```bash
   python -m venv venv
   ```

3. Activate the virtual environment:
   * **Windows**:
     ```powershell
     .\venv\Scripts\activate
     ```
   * **macOS / Linux**:
     ```bash
     source venv/bin/activate
     ```

4. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

---

## Environment Configuration

Create a `.env` file in the root of the subproject directory:

```text
GEMINI_API_KEY=your_api_key_here
```

---

## Run

To execute the Streamlit dashboard server locally, run:

```bash
streamlit run app.py
```

---

## Security

API keys and billing credentials must never be uploaded to GitHub. The `.env` file is excluded from Git tracking through configuration in `.gitignore`.

---

## Author

* **Manuela Bonvie** - *MBonvie DecisionLab*
* Built for the academic evaluation of the "Fundamentos de Inteligencia Artificial" module.
