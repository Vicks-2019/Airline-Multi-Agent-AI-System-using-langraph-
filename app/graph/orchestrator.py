from langgraph.graph import StateGraph
from app.agents.planner import planner_agent
from app.agents.support import support_agent
from app.agents.booking import booking_agent
from app.agents.pricing import pricing_agent

# State is a dict
builder = StateGraph(dict)

# Nodes
builder.add_node("planner", planner_agent)
builder.add_node("support", support_agent)
builder.add_node("booking", booking_agent)
builder.add_node("pricing", pricing_agent)

# Entry
builder.set_entry_point("planner")

# Routing
builder.add_conditional_edges(
    "planner",
    lambda state: state["next"],
    {
        "support": "support",
        "booking": "booking",
        "pricing": "pricing",
    }
)

# 🔥 FINISH POINTS (CRITICAL)
builder.set_finish_point("support")
builder.set_finish_point("booking")
builder.set_finish_point("pricing")

graph = builder.compile()
