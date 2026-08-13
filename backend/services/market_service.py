from typing import Dict, Any, List


MARKET_CROPS_DATA = [
    {
        "crop": "Maize",
        "emoji": "🌽",
        "price_per_quintal": 2250.0,
        "price_trend_percent": 8.4,
        "is_positive_trend": True,
        "cost_per_acre": 14000.0,
        "yield_per_acre_quintals": 22.0,
        "note": "Strong poultry and starch industry demand in southern and central mandis."
    },
    {
        "crop": "Cotton",
        "emoji": "🌿",
        "price_per_quintal": 7100.0,
        "price_trend_percent": 4.2,
        "is_positive_trend": True,
        "cost_per_acre": 24000.0,
        "yield_per_acre_quintals": 10.5,
        "note": "Textile mill procurement active; MSP support remains firm."
    },
    {
        "crop": "Groundnut",
        "emoji": "🥜",
        "price_per_quintal": 6200.0,
        "price_trend_percent": -1.8,
        "is_positive_trend": False,
        "cost_per_acre": 16500.0,
        "yield_per_acre_quintals": 8.0,
        "note": "Moderate price correction due to recent harvest arrivals in local APMC mandis."
    },
    {
        "crop": "Wheat",
        "emoji": "🌾",
        "price_per_quintal": 2350.0,
        "price_trend_percent": 3.5,
        "is_positive_trend": True,
        "cost_per_acre": 15000.0,
        "yield_per_acre_quintals": 18.0,
        "note": "Government procurement support and steady flour milling demand."
    },
    {
        "crop": "Soybean",
        "emoji": "🌱",
        "price_per_quintal": 4650.0,
        "price_trend_percent": 5.1,
        "is_positive_trend": True,
        "cost_per_acre": 13500.0,
        "yield_per_acre_quintals": 9.5,
        "note": "Edible oil mill buying robust across western and central market hubs."
    }
]


def calculate_market_analytics(location: str, farm_size: float, farm_unit: str = "acres") -> Dict[str, Any]:
    # Normalization multiplier (1 hectare = ~2.47 acres)
    area_multiplier = farm_size if farm_unit.lower() == "acres" else farm_size * 2.47
    area_multiplier = max(area_multiplier, 0.1)

    crop_items = []
    total_cost_sum = 0.0
    total_revenue_sum = 0.0
    total_profit_sum = 0.0

    for item in MARKET_CROPS_DATA:
        cost = round(item["cost_per_acre"] * area_multiplier, 2)
        total_yield = round(item["yield_per_acre_quintals"] * area_multiplier, 2)
        revenue = round(total_yield * item["price_per_quintal"], 2)
        profit = round(revenue - cost, 2)

        crop_items.append({
            "crop": item["crop"],
            "emoji": item["emoji"],
            "price_per_quintal": item["price_per_quintal"],
            "price_trend_percent": item["price_trend_percent"],
            "is_positive_trend": item["is_positive_trend"],
            "estimated_cost": cost,
            "expected_revenue": revenue,
            "estimated_profit": profit,
            "yield_quintals": total_yield,
            "note": item["note"]
        })

    # Summary calculations based on benchmark average
    if crop_items:
        avg_cost = sum(c["estimated_cost"] for c in crop_items) / len(crop_items)
        avg_rev = sum(c["expected_revenue"] for c in crop_items) / len(crop_items)
        avg_profit = avg_rev - avg_cost
    else:
        avg_cost, avg_rev, avg_profit = 0.0, 0.0, 0.0

    return {
        "location": location if location else "Registered Farm Location",
        "farm_size": farm_size,
        "farm_unit": farm_unit,
        "crops": crop_items,
        "total_estimated_cost": round(avg_cost, 2),
        "total_expected_revenue": round(avg_rev, 2),
        "total_estimated_profit": round(avg_profit, 2),
        "is_demo_data": True,
        "disclaimer": "Demo APMC mandi benchmark prices and calculated farm estimates. Not guaranteed future returns."
    }
