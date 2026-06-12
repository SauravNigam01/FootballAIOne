from langgraph.graph import StateGraph, END

from state import FootballState

from agents.router import router
from agents.news_agent import news_agent
from agents.summarize_agent import summarize_agent
from agents.general_agent import general_agent


# -----------------------------
# Build Graph
# -----------------------------
builder = StateGraph(FootballState)


# -----------------------------
# Nodes
# -----------------------------
builder.add_node("router", router)
builder.add_node("news", news_agent)
builder.add_node("general", general_agent)
builder.add_node("summarize", summarize_agent)


# -----------------------------
# Entry Point
# -----------------------------
builder.set_entry_point("router")


# ============ THIS IS FIXED ============
# Conditional Routing - NOW MAPS ALL INTENTS PROPERLY
def route_decision(state):
    intent = state.get("intent", "general")
    # Map all news-like intents to "news" flow
    if intent in ("news", "transfer", "injury", "rumor"):
        return "news"
    return "general"


builder.add_conditional_edges(
    "router",
    route_decision,
    {
        "news": "news",
        "general": "general"
    }
)


# -----------------------------
# News Flow (handles: news, transfer, injury, rumor)
# -----------------------------
builder.add_edge("news", "summarize")
builder.add_edge("summarize", END)


# -----------------------------
# General Flow
# -----------------------------
builder.add_edge("general", END)


# -----------------------------
# Compile Graph
# -----------------------------
graph = builder.compile()