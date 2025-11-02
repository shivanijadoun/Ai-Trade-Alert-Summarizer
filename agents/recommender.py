def recommend_action(risk_score):
    if risk_score > 9:
        return "Immediate investigation required."
    elif risk_score > 7:
        return "Review trade manually."
    else:
        return "No action needed."
