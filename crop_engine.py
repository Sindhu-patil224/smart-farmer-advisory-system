def get_crop_insights(crop):
    data = {
        "Rice": {
            "mandi": "Kalaburagi",
            "price": "₹2,100 / Quintal",
            "trend": "Stable",
            "tip": "Sell gradually",
            "today": "Check water level and remove weeds",
            "week": "Apply nitrogen fertilizer",
            "month": "Plan drainage improvement",
            "confidence": "High",
            "diary": {
                "activity": "Irrigation monitoring",
                "focus": "Water management",
                "cost": "₹1,500"
            }
        },
        "Tomato": {
            "mandi": "Bengaluru",
            "price": "₹3,200 / Quintal",
            "trend": "Volatile",
            "tip": "Sell quickly before price drops",
            "today": "Remove infected leaves",
            "week": "Spray neem oil",
            "month": "Improve soil nutrition",
            "confidence": "Medium",
            "diary": {
                "activity": "Pest spray",
                "focus": "Disease control",
                "cost": "₹2,300"
            }
        },
        "Cotton": {
            "mandi": "Raichur",
            "price": "₹6,800 / Quintal",
            "trend": "Uptrend",
            "tip": "Hold for better price",
            "today": "Inspect for bollworm",
            "week": "Apply recommended pesticide",
            "month": "Plan micronutrient spray",
            "confidence": "High",
            "diary": {
                "activity": "Field inspection",
                "focus": "Pest monitoring",
                "cost": "₹3,100"
            }
        },
        "Maize": {
            "mandi": "Hubli",
            "price": "₹2,400 / Quintal",
            "trend": "Moderate",
            "tip": "Monitor price trend",
            "today": "Check soil moisture",
            "week": "Apply balanced fertilizer",
            "month": "Plan harvesting schedule",
            "confidence": "Medium",
            "diary": {
                "activity": "Soil check",
                "focus": "Nutrient balance",
                "cost": "₹1,800"
            }
        }
    }

    return data.get(crop, None)
