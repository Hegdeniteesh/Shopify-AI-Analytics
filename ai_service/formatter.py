def explain_result(data, intent):
    if intent == "inventory":
        return {
            "answer": f"Based on the last 30 days, you sell around {data['avg_daily_sales']} units per day. You should reorder at least {data['recommended_reorder']} units to avoid stockouts next week.",
            "confidence": "medium"
        }

    return {
        "answer": "Here is the insight based on your store data.",
        "confidence": "medium"
    }
