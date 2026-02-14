from app.tools.flight_api import check_availability

def booking_agent(state):
    query = state.get("query", "")
    flights = check_availability(query)

    return {**state, "result": flights}
