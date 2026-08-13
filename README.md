# 🌱 VARCHAS – Agriculture Intelligence Platform

> **Tagline:** *"Where Intelligence Meets the Roots of Agriculture"*  
> **Mission:** *"From Guesswork to Growth."*  
> **Project Level:** B.Tech 2nd-Year Hackathon Full-Stack Prototype

---

## 🌾 About Varchas

**VARCHAS** is a unified agriculture intelligence platform designed for Indian farmers. Rather than forcing farmers to navigate disjointed apps for weather, crop advice, market rates, and disease diagnoses, Varchas consolidates these mission-critical tools into an intuitive, unified dashboard.

---

## 🚀 Core Features & Modules

1. **👨‍🌾 Farmer Authentication & Farm Profile:**
   - Secure account registration (Name, Mobile, Email, Farm Size, Unit, Location) and bcrypt password hashing.
   - Dual-identifier login (Email or Mobile Number) with JWT session tokens.
   - Dynamic profile editing that automatically synchronizes weather telemetry, market estimations, and crop inputs.

2. **🌦️ Realtime Weather & Agricultural Advisory:**
   - Dual-engine weather telemetry (Live OpenWeatherMap + Open-Meteo realtime global meteorological fallback).
   - Telemetry includes Temperature, Feels-Like, Humidity, Wind Speed, Rainfall (mm), and actionable farming-oriented advice (e.g., heatwave alerts, frost cautions, pesticide spray drift warnings).

3. **🌾 Multi-Factor Crop Recommendation Engine (`POST /analyze-farm`):**
   - Evaluates soil chemistry (pH, Nitrogen, Phosphorus, Potassium), soil moisture (%), seasonal cycles (Kharif, Rabi, Zaid), and farmer budget.
   - Outputs top recommended crop with agronomic justification, suitability score (%), secondary crop alternatives, and linked government schemes.

4. **📈 APMC Mandi Market Analytics & Farm Economics:**
   - Mandi benchmark modal prices (₹/quintal) and 24h market trends (%).
   - Dynamic backend calculation of cultivation costs, expected yield, gross revenue, and net profit customized to the farmer's registered land size.

5. **🐛 Dynamic Computer Vision Pest & Crop Disease Detection (`POST /analyze-pest`):**
   - True multi-crop & multi-disease image analysis pipeline.
   - Evaluates vegetative spectral indices, lesion patterns, and confidence metrics.
   - Integrates with an authoritative **Agricultural Knowledge Layer** (`agricultural_knowledge.py`) based on FAO and ICAR plant protection protocols.
   - Provides confidence rating (%), severity badge (Low/Moderate/High), observable symptoms, actionable fungicide/remedies, and organic IPM preventive measures.
   - Accurately identifies non-plant images or low-confidence photographs and transparently requests clearer photos rather than returning false diagnoses.

6. **🏛️ Government Portals & Schemes Connector (`GET /schemes`):**
   - Connects farmers with official central & state agricultural support programs:
     - **PM-KISAN:** ₹6,000/yr direct income support portal ([pmkisan.gov.in](https://pmkisan.gov.in/)).
     - **PMFBY:** Subsidized national crop loss insurance ([pmfby.gov.in](https://pmfby.gov.in/)).
     - **Soil Health Card Scheme:** 12-parameter soil testing & fertilizer guidance ([soilhealth.dac.gov.in](https://soilhealth.dac.gov.in/)).
     - **e-NAM:** Pan-India electronic mandi trading platform ([enam.gov.in](https://www.enam.gov.in/)).
     - **Kisan Credit Card (KCC):** 4% concessional institutional credit.
     - **PMKSY:** Up to 55% micro-irrigation (Drip/Sprinkler) subsidy.

7. **🤖 Varchas AI Agriculture Assistant (`POST /chat`):**
   - Context-aware chatbot with agricultural NLP knowledge base and LLM API support (Google Gemini / OpenAI).
   - Answers crop, soil, fertilizer, pest, weather, and market questions with clickable quick-prompts.

---

## 🔬 Pest Detection Architecture & Flow

```
User Leaf Image
      ↓
Frontend (FormData with valid .jpg/.png/.webp)
      ↓
FastAPI Backend (POST /analyze-pest)
      ↓
Vision Model (Cloud Vision AI via VISION_API_KEY OR Built-in Local CV Engine)
      ↓
Identification & Confidence Metric (< 0.60 asks for clearer photo)
      ↓
Agricultural Knowledge Layer (FAO / ICAR IPM Protocols)
      ↓
Structured JSON Response (Symptoms, Treatments, Prevention, Source)
      ↓
Varchas Dynamic Result Card
```

---

## 🛠️ Technology Stack

- **Backend:** Python 3.13, FastAPI, Pydantic v2, SQLAlchemy ORM, SQLite database (`varchas.db`), Uvicorn.
- **Computer Vision & ML:** Pillow, NumPy, OnnxRuntime / Spectral Vegetative Diagnostics.
- **Security:** Bcrypt password hashing, PyJWT authentication tokens.
- **Frontend:** Pure HTML5, CSS3, Vanilla JavaScript (Zero external bulky frameworks for fast load times).
- **APIs:** OpenWeatherMap, Open-Meteo Realtime Meteorological API, Google Gemini / OpenAI (optional).

---

## 📂 Project Structure

```
VARCHAS/
├── backend/
│   ├── main.py              # FastAPI entrypoint, CORS & route assembly
│   ├── config.py            # App settings & environment variables
│   ├── database.py          # SQLite engine & session manager
│   ├── models.py            # SQLAlchemy ORM models (User, FarmProfile, etc.)
│   ├── schemas.py           # Pydantic schemas & input validation
│   ├── auth.py              # Bcrypt hashing & JWT token handling
│   ├── routes/
│   │   ├── auth.py          # /auth/register, /auth/login, /auth/profile
│   │   ├── farm.py          # /analyze-farm
│   │   ├── weather.py       # /weather
│   │   ├── market.py        # /market
│   │   ├── pest.py          # /analyze-pest (and /pest-detection alias)
│   │   ├── schemes.py       # /schemes
│   │   └── chat.py          # /chat
│   ├── services/
│   │   ├── weather_service.py       # Live weather & agricultural alerts
│   │   ├── crop_service.py          # Multi-factor crop recommendation engine
│   │   ├── market_service.py        # Mandi prices & dynamic profit logic
│   │   ├── pest_detector.py         # Real Computer Vision diagnostic engine
│   │   ├── agricultural_knowledge.py # FAO/ICAR authoritative IPM knowledge layer
│   │   ├── schemes_service.py       # Government scheme matcher
│   │   └── ai_service.py            # Varchas AI assistant & LLM integration
│   └── requirements.txt     # Python dependencies
│
├── frontend/ (and Varchas/)
│   ├── index.html           # Main application interface
│   ├── style1.css           # Clean green agriculture design system
│   └── script1.js           # Frontend API controller & dynamic UI
│
├── .env.example             # Template for API keys
└── README.md                # Project documentation
```

---

## ⚙️ How to Run Locally for Hackathon Demonstration

### Step 1: Install Python Dependencies

In your terminal / PowerShell:
```bash
cd C:\Users\sanjanagoud\Varchas\backend
pip install -r requirements.txt
```

### Step 2: (Optional) Configure Environment Variables

Copy `.env.example` to `.env` if you wish to provide custom API keys:
```bash
copy ..\.env.example .env
```
*(Note: Varchas works completely out of the box with built-in Local Computer Vision, live Open-Meteo weather, and FAO/ICAR agricultural knowledge even if external keys are omitted!)*

### Step 3: Start the Backend Server

```bash
cd C:\Users\sanjanagoud\Varchas\backend
uvicorn main:app --reload --port 8000
```

FastAPI will start running at `http://127.0.0.1:8000`.  
View interactive Swagger API documentation at: **`http://127.0.0.1:8000/docs`**

### Step 4: Open the Frontend

Open `C:\Users\sanjanagoud\Varchas\frontend\index.html` or `C:\Users\sanjanagoud\Varchas\Varchas\index1.html` in any web browser (Chrome, Edge, Firefox), or run via Live Server on port 5500:
```bash
http://127.0.0.1:5500/frontend/index.html
```

---

## 🧪 Testing `POST /analyze-pest` via cURL / PowerShell

```powershell
curl -X POST "http://127.0.0.1:8000/analyze-pest" -F "file=@path_to_leaf_image.jpg"
```

Example JSON Response:
```json
{
  "success": true,
  "diagnosis": "Corn (Maize) Common Rust",
  "crop": "Maize",
  "pest_type": "Fungal disease (Puccinia sorghi)",
  "confidence": 0.91,
  "severity": "Moderate",
  "symptoms": [
    "Small, powdery golden-brown to cinnamon-brown pustules scattered across both upper and lower leaf surfaces.",
    "Pustules rupture epidermal tissue, releasing powdery spores that smudge on fingers."
  ],
  "recommendation": [
    "Foliar application of Azoxystrobin 18.2% + Difenoconazole 11.4% SC @ 1 ml/L or Propiconazole 25% EC @ 1 ml/L if rust appears before silking.",
    "Ensure adequate potassium nutrition to enhance natural plant defense against fungal penetration."
  ],
  "prevention": [
    "Sow certified rust-resistant hybrid varieties suited for your agro-climatic zone.",
    "Plant early in the season to escape peak airborne spore buildup."
  ],
  "warning": "AI-assisted identification. Confirm uncertain cases with a qualified agricultural expert.",
  "source": "ICAR-Indian Institute of Maize Research (IIMR) Crop Protection Portal"
}
```
