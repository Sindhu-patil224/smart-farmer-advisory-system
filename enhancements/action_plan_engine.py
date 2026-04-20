def generate_action_plan(text):

    return {
        "summary": "Leaf disease detected due to moisture stress.",
        "today": [
            "Remove infected leaves",
            "Avoid overhead irrigation"
        ],
        "next_7_days": [
            "Apply neem spray",
            "Monitor humidity"
        ],
        "next_30_days": [
            "Improve drainage",
            "Rotate crop"
        ],
        "dosage": "Neem oil 3ml/L water",
        "warnings": "Do not spray during noon heat",
        "cost_low": "₹150",
        "cost_recommended": "₹300",
        "best_spray_time": "6–8 AM or 5–7 PM"
    }
