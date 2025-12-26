def build_query(intent):
    if intent == "sales":
        return "FROM orders SHOW sum(net_sales)"
    if intent == "inventory":
        return "FROM inventory_items SHOW available"
    if intent == "customers":
        return "FROM customers SHOW count()"
    return ""
