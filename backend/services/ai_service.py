import os
import httpx
from typing import Dict, Any, Optional
from config import LLM_API_KEY


SYSTEM_PROMPT = """You are Varchas AI, a dedicated agriculture intelligence assistant for farmers.
Tagline: "Where Intelligence Meets the Roots of Agriculture - From Guesswork to Growth."
Your role:
- Provide clear, practical, and scientifically sound farming guidance (crop selection, soil nutrients, pest management, weather adaptation, mandi prices, and government schemes like PM-KISAN, PMFBY, Soil Health Card, e-NAM).
- Be polite, encouraging, and easy to understand for farmers.
- Always include actionable advice and safe dosage recommendations where applicable.
- Remind farmers that field decisions should be verified with local agricultural extension officers (Krishi Vigyan Kendra / Agronomist).
"""


async def get_llm_response(message: str, farm_context: Optional[Dict[str, Any]] = None) -> Optional[str]:
    """Calls external LLM if LLM_API_KEY is available."""
    if not LLM_API_KEY or LLM_API_KEY == "YOUR_LLM_API_KEY":
        return None

    context_str = ""
    if farm_context:
        context_str = f"\nFarmer Context: Location={farm_context.get('location', 'N/A')}, Farm Size={farm_context.get('farm_size', 'N/A')} {farm_context.get('farm_unit', 'acres')}, Name={farm_context.get('name', 'Farmer')}"

    prompt = f"{SYSTEM_PROMPT}\n{context_str}\nFarmer Question: {message}\nVarchas AI Response:"

    # Try calling Google Gemini API or OpenAI API
    try:
        if "AIza" in LLM_API_KEY:
            # Google Gemini format
            url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={LLM_API_KEY}"
            payload = {
                "contents": [{"parts": [{"text": prompt}]}]
            }
            async with httpx.AsyncClient(timeout=15.0) as client:
                resp = await client.post(url, json=payload)
                if resp.status_code == 200:
                    data = resp.json()
                    return data["candidates"][0]["content"]["parts"][0]["text"]
        else:
            # OpenAI / Generic format
            url = "https://api.openai.com/v1/chat/completions"
            headers = {"Authorization": f"Bearer {LLM_API_KEY}"}
            payload = {
                "model": "gpt-3.5-turbo",
                "messages": [
                    {"role": "system", "content": SYSTEM_PROMPT + context_str},
                    {"role": "user", "content": message}
                ],
                "temperature": 0.7
            }
            async with httpx.AsyncClient(timeout=15.0) as client:
                resp = await client.post(url, json=payload, headers=headers)
                if resp.status_code == 200:
                    data = resp.json()
                    return data["choices"][0]["message"]["content"]
    except Exception:
        pass
    return None


def get_agri_knowledge_response(message: str, farm_context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    msg = message.lower()
    loc = farm_context.get("location", "your region") if farm_context else "your region"
    size = farm_context.get("farm_size", "your") if farm_context else "your"
    unit = farm_context.get("farm_unit", "farm") if farm_context else "farm"

    # Intent 1: Government Schemes & Portals
    if any(k in msg for k in ["scheme", "portal", "pm kisan", "pm-kisan", "pmfby", "fasal bima", "enam", "e-nam", "soil health card", "kcc", "subsidy", "government"]):
        return {
            "answer": (
                "🏛️ **Government Agricultural Portals & Support Schemes:**\n\n"
                "1. **PM-KISAN (Pradhan Mantri Kisan Samman Nidhi)**\n"
                "   - *Benefit:* ₹6,000/year direct financial support in 3 equal installments.\n"
                "   - *Portal:* [pmkisan.gov.in](https://pmkisan.gov.in/)\n\n"
                "2. **PMFBY (Pradhan Mantri Fasal Bima Yojana)**\n"
                "   - *Benefit:* Low-premium crop loss insurance against drought, floods, and pests.\n"
                "   - *Portal:* [pmfby.gov.in](https://pmfby.gov.in/)\n\n"
                "3. **Soil Health Card Scheme**\n"
                "   - *Benefit:* Comprehensive 12-parameter soil testing & customized fertilizer advice.\n"
                "   - *Portal:* [soilhealth.dac.gov.in](https://soilhealth.dac.gov.in/)\n\n"
                "4. **e-NAM (National Agriculture Market)**\n"
                "   - *Benefit:* Pan-India digital mandi trading for maximum price realization.\n"
                "   - *Portal:* [enam.gov.in](https://www.enam.gov.in/)\n\n"
                "5. **Kisan Credit Card (KCC)**\n"
                "   - *Benefit:* Subsidized 4% interest crop cultivation credit up to ₹3 Lakh."
            ),
            "intent": "government_schemes",
            "suggested_actions": ["Check PM-KISAN Status", "Apply for Soil Health Card", "Explore e-NAM Mandis"]
        }

    # Intent 2: Crop Recommendation & Season
    elif any(k in msg for k in ["what crop", "which crop", "recommend", "kharif", "rabi", "zaid", "grow", "season"]):
        return {
            "answer": (
                f"🌾 **Crop Recommendation Guidance for {loc}:**\n\n"
                "The optimal crop depends on your current season and soil conditions:\n\n"
                "• **Kharif (Monsoon/June–Oct):** Maize, Cotton, Groundnut, Paddy, Soybean, Turmeric.\n"
                "• **Rabi (Winter/Nov–March):** Wheat, Mustard, Chickpea (Gram), Potato, Tomato.\n"
                "• **Zaid (Summer/March–June):** Groundnut, Moong (Green Gram), Watermelon, Cucumber.\n\n"
                f"💡 *Tip:* Use the **Crop Recommendation** tab on your Varchas dashboard to input your exact soil pH ({farm_context.get('ph', '6.5') if farm_context else '6.5'}) and NPK nutrients for a precise, calculated recommendation."
            ),
            "intent": "crop_recommendation",
            "suggested_actions": ["Open Crop Recommendation", "Check Mandi Prices", "Test Soil Parameters"]
        }

    # Intent 3: Pest & Disease
    elif any(k in msg for k in ["pest", "disease", "fungus", "blight", "rust", "leaf", "spot", "insect", "spray", "pesticide"]):
        return {
            "answer": (
                "🐛 **Crop Protection & Pest Diagnostic Advice:**\n\n"
                "1. **Blight & Leaf Spots:** If leaves show dark circular concentric rings (Early Blight) or water-soaked lesions (Late Blight), apply Mancozeb (2.5 g/L) or Copper Oxychloride spray.\n"
                "2. **Rust Pustules:** For golden-brown powdery pustules on maize/wheat leaves, apply Propiconazole 25 EC (1 ml/L).\n"
                "3. **Sucking Pests (Aphids/Whiteflies):** Spray Neem oil (5ml/L) or Imidacloprid (0.5 ml/L).\n\n"
                "📸 *Upload a clear leaf photo in the **Pest Detection** tab on Varchas for immediate computer vision analysis.*"
            ),
            "intent": "pest_detection",
            "suggested_actions": ["Upload Image to Pest Detection", "View Organic Spray Guide", "Check Weather Humidity"]
        }

    # Intent 4: Soil Health & pH
    elif any(k in msg for k in ["soil", "ph", "nitrogen", "phosphorus", "potassium", "npk", "fertilizer", "urea", "dap"]):
        return {
            "answer": (
                "🧪 **Soil Health & Nutrient Management:**\n\n"
                "• **Soil pH Balance:** Most staple crops (Maize, Wheat, Cotton) thrive in pH **6.0 to 7.5**. If soil is too acidic (pH < 5.5), apply agricultural lime. If alkaline (pH > 8.0), add gypsum or organic compost.\n"
                "• **Nitrogen (N):** Essential for vegetative leafy growth. Use split doses of Urea/Neem-coated urea.\n"
                "• **Phosphorus (P):** Crucial for strong root development. Apply DAP or Single Super Phosphate (SSP) at basal sowing.\n"
                "• **Potassium (K):** Enhances disease resistance and grain filling. Apply Muriate of Potash (MOP).\n\n"
                "🌿 *Get your Soil Health Card tested every two years through the national portal.*"
            ),
            "intent": "soil_management",
            "suggested_actions": ["Enter Soil NPK in Crop Form", "Visit Soil Health Card Portal"]
        }

    # Intent 5: Weather & Irrigation
    elif any(k in msg for k in ["weather", "rain", "temperature", "water", "irrigation", "heat", "frost"]):
        return {
            "answer": (
                f"🌦️ **Weather & Irrigation Guidance for {loc}:**\n\n"
                "• **High Temperature Days:** Irrigate in early morning or late evening to minimize evaporation losses.\n"
                "• **Spraying Caution:** Never spray pesticides or liquid fertilizers if wind speed exceeds 20 km/h or rain is forecasted within 6 hours.\n"
                "• **Waterlogging Protection:** Ensure field drainage channels are clear before heavy monsoon showers.\n\n"
                "📊 *Check the **Weather Report** tab on your Varchas dashboard for real-time live meteorological telemetry.*"
            ),
            "intent": "weather_advice",
            "suggested_actions": ["Check Live Weather Report", "Explore Drip Irrigation Subsidy"]
        }

    # Intent 6: Market Prices & Profit
    elif any(k in msg for k in ["market", "price", "profit", "mandi", "rate", "cost", "revenue", "quintal", "sell"]):
        return {
            "answer": (
                f"📈 **Market Analytics & Farm Profit Economics:**\n\n"
                f"For your {size} {unit} farm in {loc}:\n"
                "• **Maize:** ₹2,250 / quintal (Steady demand in poultry & feed sectors).\n"
                "• **Cotton:** ₹7,100 / quintal (High-value cash crop with solid MSP support).\n"
                "• **Groundnut:** ₹6,200 / quintal (Profitable oilseed with low nitrogen costs).\n"
                "• **Wheat:** ₹2,350 / quintal (Standard MSP backed winter staple).\n\n"
                "💡 *View the **Market Analytics** tab on Varchas for detailed cost, expected yield, and profit projections tailored to your farm size.*"
            ),
            "intent": "market_analytics",
            "suggested_actions": ["View Market Analytics", "Visit e-NAM Portal"]
        }

    # Default Varchas AI Greeting & General Assistant
    return {
        "answer": (
            f"🌱 Hello! I am **Varchas AI**, your Unified Agriculture Intelligence Assistant.\n\n"
            f"I can help you make data-driven decisions for your farm in **{loc}** ({size} {unit}):\n\n"
            "1. 🌾 **Crop Recommendations:** Find the best crop based on your soil pH, NPK, and season.\n"
            "2. 🌦️ **Weather Intelligence:** Live forecasts, rainfall alerts, and spraying advice.\n"
            "3. 🐛 **Pest & Disease Detection:** Upload a plant photo for instant CV diagnostics.\n"
            "4. 📈 **Market Mandi Analytics:** Estimated costs, revenues, and net profits.\n"
            "5. 🏛️ **Government Schemes:** Access PM-KISAN, PMFBY, Soil Health Card, e-NAM, and KCC.\n\n"
            "How can I assist your farm today?"
        ),
        "intent": "general_greeting",
        "suggested_actions": ["What crop should I grow?", "Check government schemes", "Diagnose a plant disease"]
    }


async def process_chat_message(message: str, farm_context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    # 1. Try external LLM if configured
    llm_ans = await get_llm_response(message, farm_context)
    if llm_ans:
        return {
            "answer": llm_ans,
            "intent": "llm_generated",
            "suggested_actions": ["Ask follow-up question", "View Dashboard", "Check Crop Recommendation"]
        }

    # 2. Agricultural Knowledge Engine
    return get_agri_knowledge_response(message, farm_context)
