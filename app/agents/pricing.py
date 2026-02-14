from app.tools.pricing_engine import calculate_price

def pricing_agent(state):
    query = state.get("query", "")
    price = calculate_price(query)

    return {**state, "result": price}
