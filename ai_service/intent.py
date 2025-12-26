def detect_intent(question):
    q = question.lower()
    if "inventory" in q or "stock" in q:
        return "inventory"
    if "sales" in q or "sell" in q:
        return "sales"
    if "customer" in q:
        return "customers"
    return "general"
