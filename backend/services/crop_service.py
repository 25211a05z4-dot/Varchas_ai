from typing import Dict, Any, List
from schemas import FarmAnalysisRequest


CROP_DATABASE = [
    {
        "name": "Maize",
        "category": "Cereal / Grain",
        "seasons": ["Kharif", "Zaid", "Rabi"],
        "min_ph": 5.5,
        "max_ph": 7.5,
        "min_n": 60,
        "min_p": 30,
        "min_k": 40,
        "min_moisture": 25,
        "max_moisture": 65,
        "min_budget_per_acre": 15000,
        "description": "High yield potential, versatile feeding and industrial crop.",
        "soil_suitability": "Well-drained loamy or sandy-loam soils with moderate fertility."
    },
    {
        "name": "Cotton",
        "category": "Cash / Fiber Crop",
        "seasons": ["Kharif"],
        "min_ph": 5.8,
        "max_ph": 8.2,
        "min_n": 70,
        "min_p": 35,
        "min_k": 50,
        "min_moisture": 30,
        "max_moisture": 70,
        "min_budget_per_acre": 25000,
        "description": "High-value commercial fiber crop well-suited for black cotton and deep alluvial soils.",
        "soil_suitability": "Deep, fertile, well-aerated soils with good moisture retention."
    },
    {
        "name": "Groundnut",
        "category": "Oilseed / Legume",
        "seasons": ["Kharif", "Zaid"],
        "min_ph": 5.8,
        "max_ph": 7.2,
        "min_n": 20,
        "min_p": 40,
        "min_k": 35,
        "min_moisture": 20,
        "max_moisture": 50,
        "min_budget_per_acre": 18000,
        "description": "Nitrogen-fixing legume oilseed with low nitrogen demand and excellent soil improvement qualities.",
        "soil_suitability": "Light sandy-loam soil that allows easy pod pegging and harvesting."
    },
    {
        "name": "Wheat",
        "category": "Cereal",
        "seasons": ["Rabi"],
        "min_ph": 6.0,
        "max_ph": 7.8,
        "min_n": 80,
        "min_p": 40,
        "min_k": 40,
        "min_moisture": 30,
        "max_moisture": 60,
        "min_budget_per_acre": 18000,
        "description": "Staple Rabi cereal crop with consistent market demand and government MSP backing.",
        "soil_suitability": "Well-drained fertile loamy to clay-loamy soils."
    },
    {
        "name": "Paddy (Rice)",
        "category": "Cereal",
        "seasons": ["Kharif", "Rabi"],
        "min_ph": 5.0,
        "max_ph": 6.8,
        "min_n": 90,
        "min_p": 40,
        "min_k": 50,
        "min_moisture": 55,
        "max_moisture": 95,
        "min_budget_per_acre": 22000,
        "description": "Primary water-intensive cereal crop suitable for clayey and alluvial lowlands with assured water.",
        "soil_suitability": "Clayey and silty soils with high water holding capacity."
    },
    {
        "name": "Mustard",
        "category": "Oilseed",
        "seasons": ["Rabi"],
        "min_ph": 6.0,
        "max_ph": 7.8,
        "min_n": 40,
        "min_p": 25,
        "min_k": 30,
        "min_moisture": 15,
        "max_moisture": 45,
        "min_budget_per_acre": 12000,
        "description": "Low water requirement oilseed crop ideal for semi-arid conditions during winter.",
        "soil_suitability": "Light to medium loamy soils."
    },
    {
        "name": "Chickpea (Gram)",
        "category": "Pulse / Legume",
        "seasons": ["Rabi"],
        "min_ph": 6.0,
        "max_ph": 7.5,
        "min_n": 15,
        "min_p": 45,
        "min_k": 30,
        "min_moisture": 15,
        "max_moisture": 40,
        "min_budget_per_acre": 14000,
        "description": "Drought-tolerant pulse crop that enriches soil nitrogen and thrives on residual moisture.",
        "soil_suitability": "Well-drained deep clay or loam soil with no waterlogging."
    },
    {
        "name": "Soybean",
        "category": "Oilseed / Legume",
        "seasons": ["Kharif"],
        "min_ph": 6.0,
        "max_ph": 7.2,
        "min_n": 25,
        "min_p": 50,
        "min_k": 40,
        "min_moisture": 30,
        "max_moisture": 65,
        "min_budget_per_acre": 16000,
        "description": "High-protein commercial oilseed crop suitable for rainfed and irrigated Kharif cultivation.",
        "soil_suitability": "Fertile loam with good organic matter and proper drainage."
    },
    {
        "name": "Tomato",
        "category": "Horticulture",
        "seasons": ["Kharif", "Rabi", "Zaid"],
        "min_ph": 6.0,
        "max_ph": 6.8,
        "min_n": 75,
        "min_p": 50,
        "min_k": 60,
        "min_moisture": 40,
        "max_moisture": 70,
        "min_budget_per_acre": 35000,
        "description": "High-return commercial vegetable crop requiring frequent management and good market access.",
        "soil_suitability": "Rich sandy loam to clay loam with high organic content."
    }
]


def evaluate_crop_suitability(crop: Dict[str, Any], data: FarmAnalysisRequest) -> Dict[str, Any]:
    score = 0.0
    reasons = []

    # 1. Season Match (Crucial: 40 points)
    if data.season in crop["seasons"]:
        score += 40.0
        reasons.append(f"Well-adapted for {data.season} cultivation cycle")
    else:
        score -= 50.0  # Incompatible season penalty

    # 2. pH Match (20 points)
    if crop["min_ph"] <= data.ph <= crop["max_ph"]:
        score += 20.0
        reasons.append(f"Soil pH {data.ph} falls inside optimal range ({crop['min_ph']} - {crop['max_ph']})")
    elif abs(data.ph - crop["min_ph"]) <= 0.6 or abs(data.ph - crop["max_ph"]) <= 0.6:
        score += 10.0
        reasons.append(f"Soil pH {data.ph} is acceptable with minor soil conditioning")
    else:
        score -= 15.0

    # 3. Moisture Match (15 points)
    if crop["min_moisture"] <= data.moisture <= crop["max_moisture"]:
        score += 15.0
        reasons.append(f"Moisture level ({data.moisture}%) matches crop water requirement")
    elif data.moisture > crop["max_moisture"] and "Paddy" in crop["name"]:
        score += 15.0
        reasons.append("High moisture is favorable for paddy cultivation")
    else:
        score += 5.0

    # 4. NPK Balance (15 points)
    n_ratio = min(data.nitrogen / max(crop["min_n"], 1), 1.5)
    p_ratio = min(data.phosphorus / max(crop["min_p"], 1), 1.5)
    k_ratio = min(data.potassium / max(crop["min_k"], 1), 1.5)
    npk_avg = (n_ratio + p_ratio + k_ratio) / 3.0
    score += min(npk_avg * 10.0, 15.0)

    # 5. Budget Adequacy (10 points)
    budget_per_acre = data.budget / max(data.land_size, 0.1)
    if budget_per_acre >= crop["min_budget_per_acre"]:
        score += 10.0
        reasons.append(f"Farm budget (₹{int(budget_per_acre):,}/acre) adequately covers input costs")
    else:
        score += 4.0
        reasons.append("Low capital requirement option")

    confidence = round(min(max(score / 100.0, 0.40), 0.96), 2)

    return {
        "crop_name": crop["name"],
        "category": crop["category"],
        "score": score,
        "confidence": confidence,
        "reasons": reasons,
        "description": crop["description"],
        "soil_suitability": crop["soil_suitability"]
    }


def recommend_crop(data: FarmAnalysisRequest) -> Dict[str, Any]:
    evaluations = []
    for crop in CROP_DATABASE:
        res = evaluate_crop_suitability(crop, data)
        evaluations.append(res)

    # Sort by agronomic score descending
    evaluations.sort(key=lambda x: x["score"], reverse=True)

    top_crop = evaluations[0]
    secondary_crops = [e["crop_name"] for e in evaluations[1:4] if e["score"] > 30]

    if not secondary_crops:
        secondary_crops = ["Maize", "Groundnut"]

    detailed_reason = (
        f"{top_crop['crop_name']} is the most suitable recommendation for your farm in {data.location}. "
        f"{' '.join(top_crop['reasons'])}. {top_crop['soil_suitability']}"
    )

    # Formulate linked government schemes based on crop and conditions
    applicable_schemes = []
    applicable_schemes.append({
        "name": "Pradhan Mantri Fasal Bima Yojana (PMFBY)",
        "portal": "PMFBY National Crop Insurance Portal",
        "url": "https://pmfby.gov.in/",
        "benefit": f"Comprehensive crop insurance coverage against weather and pest risks for {top_crop['crop_name']}.",
        "reason": f"Protects {data.season} season investments for your {data.land_size} acre farm."
    })
    applicable_schemes.append({
        "name": "e-NAM (National Agriculture Market)",
        "portal": "e-NAM Agri Mandi Portal",
        "url": "https://www.enam.gov.in/",
        "benefit": f"Direct digital marketing and transparent mandi bidding for harvested {top_crop['crop_name']}.",
        "reason": "Eliminates intermediaries and secures competitive wholesale mandi pricing."
    })
    applicable_schemes.append({
        "name": "Soil Health Card Scheme",
        "portal": "National Soil Health Portal",
        "url": "https://soilhealth.dac.gov.in/",
        "benefit": f"Personalized nutrient dosage recommendations based on your pH ({data.ph}) and NPK test values.",
        "reason": "Optimize fertilizer expenditure and improve yield productivity."
    })

    return {
        "recommended_crop": top_crop["crop_name"],
        "reason": detailed_reason,
        "confidence_score": top_crop["confidence"],
        "secondary_crops": secondary_crops,
        "farm_data": {
            "location": data.location,
            "land_size": data.land_size,
            "season": data.season,
            "budget": data.budget,
            "ph": data.ph,
            "nitrogen": data.nitrogen,
            "phosphorus": data.phosphorus,
            "potassium": data.potassium,
            "moisture": data.moisture
        },
        "applicable_schemes": applicable_schemes,
        "disclaimer": "Prototype agronomic recommendation engine. Verify agricultural decisions with appropriate local expertise."
    }
