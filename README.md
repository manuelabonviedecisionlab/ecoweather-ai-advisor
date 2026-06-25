# EcoWeather AI Advisor

### Smart Climate, Air Quality & Sustainability Assistant

---

## 🌍 Description

**EcoWeather AI Advisor** is a Streamlit-based intelligent dashboard that combines real-time weather forecast, air quality metrics, and solar radiation data from the Open-Meteo public API with the generative AI capabilities of the Gemini API (using the `gemini-1.5-flash` model).

The application provides real-time climate insights, solar potential indicators, air quality risk assessments, and personalized sustainability recommendations through a grounded AI chatbot interface.

This project is built following the **Spec-Driven Development (SDD)** methodology as part of the academic evaluation for the *Fundamentos de Inteligencia Artificial* module.

---

## ✨ Features

- **📍 Dynamic Geocoding**: Selector for preset cities (Málaga, Madrid, Barcelona, Valencia, Sevilla, Bilbao, Marbella, London, Berlin) and a live search input resolving coordinates dynamically via Open-Meteo Geocoding API.
- **⛅ Climate Dashboard**: Real-time widgets showing temperature, humidity, wind speed, and maximum/minimum forecast curves.
- **🍃 Air Quality Monitoring**: Qualititative air quality levels (EEA standard) based on PM2.5 and NO2 indices, paired with safety warnings.
- **☀️ Solar Energy Potential**: Real-time direct radiation charts and daily accumulation curves to optimize photovoltaic energy use and EV charging.
- **🤖 Grounded AI Advisor**: A Gemini-powered conversational assistant locked strictly to Open-Meteo context to avoid hallucinations.
- **🔒 Graceful Fallback**: Under network failure or if no `GEMINI_API_KEY` is provided, the application runs on a local heuristic rules engine with offline data caches.

---

## 🛠️ Tech Stack

- **Python** (version 3.9+)
- **Streamlit** (User Interface)
- **Open-Meteo API** (Geocoding, Forecast, and Air Quality)
- **Gemini API** (`google-generativeai` SDK)
- **Plotly & Pandas** (Data processing and visualization)
- **Requests & python-dotenv** (API connection & configuration)

---

## 📂 Project Structure

```text
ecoweather-ai-advisor/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env.example
│
├── docs/
│   ├── SPECIFICATIONS.md
│   ├── data-sources.md
│   ├── prompt-design.md
│   ├── testing-report.md
│   ├── demo-video-script.md
│   └── screenshots/
│
├── task.md
├── memory.md
├── walkthrough.md
│
├── src/
│   ├── api_client.py
│   ├── charts.py
│   ├── llm_advisor.py
│   └── utils.py
│
└── assets/
    └── logo.png
```

---

## 🚀 Installation & Local Execution

### 1. Pre-requisites
Make sure you have **Python 3.9+** installed on your system.

### 2. Clone the subproject folder
Navigate to the root of the project:
```bash
cd projects/ecoweather-ai-advisor
```

### 3. Set up virtual environment
* **Windows (PowerShell)**:
  ```powershell
  python -m venv venv
  .\venv\Scripts\activate
  ```
* **macOS / Linux**:
  ```bash
  python3 -m venv venv
  source venv/bin/activate
  ```

### 4. Install dependencies
```bash
pip install -r requirements.txt
```

### 5. Environment Variables Setup
Create a `.env` file in the root of the subproject directory:
```text
GEMINI_API_KEY=your_api_key_here
```
*(If the key is left empty, the application runs automatically using the Offline Rule-Based Engine).*

### 6. Run the Application
Start the Streamlit development server:
```bash
streamlit run app.py
```

---

## ☁️ Deployment on Streamlit Cloud

To host this project on Streamlit Cloud:
1. Push the subproject repository to GitHub:
   - **Repository**: `manuelabonviedecisionlab/ecoweather-ai-advisor`
   - **Branch**: `main`
   - **Main file path**: `app.py`
2. Connect the repository to your Streamlit Cloud account.
3. Add your `GEMINI_API_KEY` under the app settings in **Advanced Settings -> Secrets**:
   ```toml
   GEMINI_API_KEY = "your_real_gemini_key_here"
   ```

---

## 📐 SDD Methodology & Quality Standards

This project has been developed under **Spec-Driven Development** guidelines. All technical decisions, system prompts, data sources, and checklists are registered inside:
- `docs/SPECIFICATIONS.md`
- `task.md`
- `memory.md`
- `walkthrough.md`

---

## 🔒 Security

- Credentials and environment secrets are never versioned in Git.
- The `.gitignore` file excludes `.env`, `.env.local`, `.env.production` and `.streamlit/secrets.toml`.
- API keys are not hardcoded in the codebase and are handled through environment injection.

---

## 🎥 Demo Video

*(Link to the 3-minute evaluation video demonstration will go here)*

---

## 🔗 Portfolio

Visit the official portfolio project presentation:
👉 [MBonvie DecisionLab - EcoWeather AI Advisor](https://www.mbonviedecisionlab.es/projects/ecoweather-ai-advisor)

---

## ✍️ Author

**Manuela Bonvie**  
*Founder & Director, MBonvie DecisionLab*  
Fundamentos de Inteligencia Artificial
