import json
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.3,
    api_key=os.getenv("GROQ_API_KEY")
)

def summarize_agent(state):
    """
    LangGraph node:
    Takes articles from state
    Generates consolidated football news briefing
    """

    articles = state.get("articles", [])

    if not articles:
        state["answer"] = "⚠️ No football news found at the moment. Try asking about:\n- Latest transfers\n- Recent matches\n- Player injuries\n- League standings\n- Specific clubs or players"
        return state

    # Filter to only football articles
    football_articles = [
        article for article in articles
        if article and isinstance(article, dict)
    ]

    if not football_articles:
        state["answer"] = "⚠️ No football news found at the moment. Try asking about:\n- Latest transfers\n- Recent matches\n- Player injuries\n- League standings\n- Specific clubs or players"
        return state

    # Convert articles into formatted JSON
    articles_json = json.dumps(football_articles, indent=2)

    prompt = f"""You are a football/soccer news analyst.

Task:
- Use ONLY the articles supplied in this request.
- Summarize key football/soccer developments, transfers, injuries, or match results.
- Ignore any non-soccer content (NBA, NFL, cricket, etc.).
- If no relevant articles found, say: "No football news available at the moment."

Output:
- Keep response concise (2-3 sentences per topic)
- Be factual and reference the articles
- Format clearly with bullet points if multiple updates

Articles to summarize:
{articles_json}
"""

    try:
        response = llm.invoke(prompt)
        state["answer"] = response.content
    except Exception as e:
        state["answer"] = f"Error processing articles: {str(e)}"

    return state