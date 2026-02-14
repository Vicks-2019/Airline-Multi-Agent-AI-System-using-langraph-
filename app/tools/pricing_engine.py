def calculate_price(query):
    base_price = 5000
    if "business" in query.lower():
        return base_price * 2
    return base_price
