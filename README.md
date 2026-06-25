# EcoWeather AI Advisor

## Description

EcoWeather AI Advisor is a Streamlit application that combines real-time weather, air quality and solar radiation data from Open-Meteo with an AI assistant that provides sustainability, energy and health recommendations based on real API data.

---

## Features

* **Weather Dashboard**: Real-time KPIs for temperature, wind speed, and humidity, along with dynamic hourly trends.
* **Air Quality Dashboard**: Live updates on PM2.5 and NO2 concentrations with classification categories.
* **Solar Radiation Analysis**: Detailed monitoring of solar energy potential for photovoltaic panel usage.
* **AI Chatbot**: Intelligent chatbot powered by Google Gemini that answers questions strictly based on live metrics.
* **Sustainability Recommendations**: Local recommendations for energy storage, EV charging, and health precautions.
* **API Error Handling**: Clean, user-friendly fallback mechanisms if Open-Meteo endpoints are rate-limited or offline.
* **Environment Variable Security**: Isolated keys and strict git-ignore rules for credentials safety.

---

## Technologies

* **Python**
* **Streamlit**
* **Open-Meteo API** (Geocoding, Forecast & Air Quality)
* **Gemini API** (`gemini-1.5-flash` model)
* **Plotly** (Interactive data charts)
* **Pandas** (Data cleaning & structuring)
* **Requests** (HTTP client)

---

## Installation

1. Navigate to the project folder:
   ```bash
   cd projects/ecoweather-ai-advisor/
   ```

2. Create a virtual environment:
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

## Environment Variables

Create a `.env` file in the root of the subproject directory:

```text
GEMINI_API_KEY=your_api_key_here
```

---

## Run

To execute the Streamlit dashboard and chatbot locally, run:

```bash
streamlit run app.py
```

---

## Security

API keys must not be uploaded to GitHub. The `.env` file is excluded from git tracking through the `.gitignore` settings.

---

## Author

* **Manuela Bonvie** - *MBonvie DecisionLab*
* Built for the academic evaluation of the "Fundamentos de Inteligencia Artificial" module.
