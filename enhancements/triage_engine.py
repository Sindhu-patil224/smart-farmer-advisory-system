def evaluate_risk(context):

    high_risk_keywords = ["wilting", "fungal", "severe"]

    risk = any(word in context["question"].lower() for word in high_risk_keywords)

    return {
        "escalate": risk,
        "reason": "Potential crop loss detected" if risk else "Normal advisory"
    }
