from typing import Dict, Any, List


GOVERNMENT_SCHEMES_CATALOG = [
    {
        "id": "pm_kisan",
        "name": "Pradhan Mantri Kisan Samman Nidhi",
        "short_name": "PM-KISAN",
        "category": "Direct Income Support",
        "benefit": "₹6,000 per year transferred in 3 equal installments (₹2,000 every 4 months) directly to your bank account.",
        "description": "Central sector scheme providing income support to all landholding farmer families across India to supplement financial needs for agricultural inputs.",
        "portal_name": "PM-KISAN Official Portal",
        "portal_url": "https://pmkisan.gov.in/",
        "eligibility_rule": "All landholding farmer families with cultivable land.",
        "criteria": lambda size, unit, budget: True,
        "match_reason": "Applicable to all registered landholding farmers with cultivable land."
    },
    {
        "id": "pm_fby",
        "name": "Pradhan Mantri Fasal Bima Yojana",
        "short_name": "PMFBY",
        "category": "Crop Insurance",
        "benefit": "Comprehensive financial support & insurance coverage for crop loss/damage due to non-preventable natural risks.",
        "description": "Subsidized crop insurance with lowest premium rates (2% for Kharif food/oilseeds, 1.5% for Rabi, and 5% for annual commercial/horticultural crops).",
        "portal_name": "PMFBY National Portal",
        "portal_url": "https://pmfby.gov.in/",
        "eligibility_rule": "Farmers growing notified crops in notified areas including sharecroppers and tenant farmers.",
        "criteria": lambda size, unit, budget: True,
        "match_reason": "Essential insurance safeguard for your crop cycle against drought, pests, unseasonal rain, and cyclone risks."
    },
    {
        "id": "soil_health_card",
        "name": "Soil Health Card Scheme",
        "short_name": "Soil Health Card",
        "category": "Soil & Nutrient Management",
        "benefit": "Customized soil test report assessing 12 macro/micro nutrients with dosage advice to reduce input costs by 15-20%.",
        "description": "Government scheme assisting farmers in testing soil health and receiving crop-wise fertilizer dosage recommendations.",
        "portal_name": "National Soil Health Portal",
        "portal_url": "https://soilhealth.dac.gov.in/",
        "eligibility_rule": "All farmers across all States and Union Territories.",
        "criteria": lambda size, unit, budget: True,
        "match_reason": "Directly links to your farm's pH and NPK conditions to prevent fertilizer overspending."
    },
    {
        "id": "e_nam",
        "name": "National Agriculture Market",
        "short_name": "e-NAM",
        "category": "Market & Produce Sale",
        "benefit": "Pan-India electronic trading portal connecting 1,400+ APMC mandis for online bidding and better price realization.",
        "description": "Enables farmers to showcase crop produce online to nationwide buyers, access real-time mandi prices, and receive direct e-payments.",
        "portal_name": "e-NAM National Portal",
        "portal_url": "https://www.enam.gov.in/",
        "eligibility_rule": "Any farmer with marketable agricultural produce.",
        "criteria": lambda size, unit, budget: True,
        "match_reason": "Empowers you to track mandi prices across India and sell directly without middleman cuts."
    },
    {
        "id": "kcc",
        "name": "Kisan Credit Card Scheme",
        "short_name": "KCC",
        "category": "Agricultural Credit & Loans",
        "benefit": "Low-interest credit up to ₹3 Lakh at an effective interest rate of 4% per annum (with 3% prompt repayment incentive).",
        "description": "Provides timely short-term credit to meet cultivation expenses, post-harvest costs, and farm maintenance.",
        "portal_name": "myScheme KCC Portal",
        "portal_url": "https://www.myscheme.gov.in/schemes/kcc",
        "eligibility_rule": "Individual/joint farmers, owner cultivators, tenant farmers, and self-help groups.",
        "criteria": lambda size, unit, budget: budget < 100000 or size <= 5.0,
        "match_reason": "Recommended for your farm budget to secure affordable institutional credit for seeds and fertilizers."
    },
    {
        "id": "pmksy",
        "name": "Pradhan Mantri Krishi Sinchayee Yojana (Per Drop More Crop)",
        "short_name": "PMKSY Micro-Irrigation",
        "category": "Irrigation Subsidy",
        "benefit": "Up to 55% financial subsidy for Small & Marginal farmers (45% for other farmers) on Drip and Sprinkler irrigation systems.",
        "description": "Promotes micro-irrigation technologies to enhance water-use efficiency, conserve energy, and boost crop productivity.",
        "portal_name": "PMKSY Official Portal",
        "portal_url": "https://pmksy.gov.in/",
        "eligibility_rule": "Farmers holding agricultural land with accessible water source.",
        "criteria": lambda size, unit, budget: True,
        "match_reason": "Helps install water-efficient drip/sprinkler systems on your land with government subsidy support."
    }
]


def get_applicable_schemes(farm_size: float, farm_unit: str, location: str, budget: float = 50000.0) -> Dict[str, Any]:
    matched_schemes = []

    for scheme in GOVERNMENT_SCHEMES_CATALOG:
        is_eligible = scheme["criteria"](farm_size, farm_unit, budget)
        matched_schemes.append({
            "id": scheme["id"],
            "name": scheme["name"],
            "short_name": scheme["short_name"],
            "category": scheme["category"],
            "benefit": scheme["benefit"],
            "description": scheme["description"],
            "portal_name": scheme["portal_name"],
            "portal_url": scheme["portal_url"],
            "eligibility": scheme["eligibility_rule"],
            "is_eligible": is_eligible,
            "match_reason": scheme["match_reason"]
        })

    return {
        "schemes": matched_schemes,
        "farmer_summary": {
            "farm_size": farm_size,
            "farm_unit": farm_unit,
            "location": location,
            "total_schemes_available": len(matched_schemes)
        }
    }
