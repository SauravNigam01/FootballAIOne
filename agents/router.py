def router(state):
    """
    Route queries to appropriate agent based on intent.
    Returns: "news" for news queries, "general" for factual questions.
    """

    query = state["query"].lower()

    # Keywords that indicate user wants NEWS (real-time updates)
    news_keywords = (
        "latest", "news", "today", "breaking", "headlines",
        "recent", "update", "updates", "what happened", "just",
        "happened", "reports", "says", "claims", "announced",
        "revealed", "confirmed", "official", "signing", "announced"
    )

    # Specific news-related football queries
    news_intents = ("transfer", "injury", "rumor", "signing", "deal")

    # Check for transfer/injury/rumor/signing mentions
    if any(intent in query for intent in news_intents):
        state["intent"] = "news"
        return state

    # Check for general news keywords
    if any(keyword in query for keyword in news_keywords):
        state["intent"] = "news"
        return state

    # Default to general knowledge questions
    state["intent"] = "general"
    return state