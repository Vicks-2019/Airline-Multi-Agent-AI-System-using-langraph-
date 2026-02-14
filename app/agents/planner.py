def planner_agent(state):
    query = state.get("query", "").lower()

    if "book" in query:
        return {**state, "next": "booking"}
    elif "price" in query:
        return {**state, "next": "pricing"}
    else:
        return {**state, "next": "support"}
