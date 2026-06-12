import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.2,
    api_key=os.getenv("GROQ_API_KEY"),
)


def general_agent(state):
    """Answer football-related questions directly without forcing the news pipeline."""

    query = state.get("query", "")

    prompt = f"""
You are a helpful football assistant.
Answer the user's question clearly and concisely using factual football knowledge.
If the question is about a player, club, competition, or history, give a short answer in 2-4 sentences.
Do not mention news articles or sources unless the user explicitly asks for them.

User question: {query}
"""

    try:
        response = llm.invoke(prompt)
        state["answer"] = response.content
    except Exception as exc:
        state["answer"] = f"I could not answer that right now: {exc}"

    return state
