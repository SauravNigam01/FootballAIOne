import os

import requests
from dotenv import load_dotenv

load_dotenv()


FOOTBALL_TERMS = (
    "football",
    "soccer",
    "premier league",
    "la liga",
    "serie a",
    "bundesliga",
    "ligue 1",
    "champions league",
    "europa league",
    "world cup",
    "world cup 2026",
    "international football",
    "uefa",
    "fifa",
    "mls",
    "manchester united",
    "real madrid",
    "barcelona",
    "arsenal",
    "chelsea",
    "liverpool",
    "juventus",
    "bayern",
    "psg",
    "atletico madrid",
    "inter milan",
    "napoli",
    "ac milan",
    "man city",
    "tottenham",
    "celtic",
    "messi",
    "mbappe",
    "ronaldo",
    "neymar",
    "casemiro",
    "salah",
    "haaland",
    "bellingham",
    "transfer window",
    "football transfer",
    "goal",
    "goalkeeper",
    "midfielder",
    "striker",
    "defender",
    "offside",
    "penalty",
    "football league",
    "fa cup",
    "copa del rey",
    "dfl cup",
    "coupe de france",
    "coppa italia",
)

NON_FOOTBALL_TERMS = (
    "nfl",
    "nba",
    "nhl",
    "mlb",
    "baseball",
    "softball",
    "ice hockey",
    "hockey",
    "trap shooting",
    "clay target",
    "wrestling",
    "nascar",
    "golf",
    "tennis",
    "boxing",
    "lacrosse",
    "super bowl",
    "american football",
    "college football",
    "cricket",
    "rugby",
    "volleyball",
    "basketball",
    "badminton",
    "swimming",
    "athletics",
    "track and field",
    "cycling",
    "rowing",
    "gymnastics",
    "weightlifting",
    "sumo",
    "martial arts",
    "mma",
    "ufc",
    "disease",
    "diseases",
    "medical",
    "virus",
    "pandemic",
    "vaccine",
    "infection",
    "treatment",
    "election",
    "politics",
    "economy",
    "celebrity",
    "movie",
    "music",
    "entertainment",
)


def _looks_like_football_article(article):
    if not isinstance(article, dict):
        return False

    text = " ".join(
        [
            str(article.get("title") or ""),
            str(article.get("description") or ""),
            str(article.get("url") or ""),
        ]
    ).lower()

    # Exclude if contains any non-football sports terms
    if any(term in text for term in NON_FOOTBALL_TERMS):
        return False

    # Must contain at least one football/soccer term
    return any(term in text for term in FOOTBALL_TERMS)


def get_news():
    free_news_api_key = (
        os.getenv("FREE_NEWS_API_KEY")
        or os.getenv("FREENEWS_API_KEY")
        or os.getenv("NEWS_API_KEY")
    )
    newsdata_api_key = os.getenv("NEWSDATA_API_KEY")

    try:
        if free_news_api_key:
            free_news_response = requests.get(
                "https://api.freenewsapi.io/v1/news",
                params={
                    "q": "soccer OR football OR premier league OR la liga OR champions league OR world cup OR mls OR fifa",
                    "language": "en",
                    "country": "us",
                },
                headers={"x-api-key": free_news_api_key},
                timeout=30,
            )

            if free_news_response.ok:
                payload = free_news_response.json()
                articles = payload.get("data", [])

                filtered_articles = [
                    article
                    for article in articles
                    if _looks_like_football_article(article)
                ]

                if filtered_articles:
                    return {"articles": filtered_articles}

            if free_news_response.status_code not in (401, 403):
                return {
                    "error": "News API request failed.",
                    "status_code": free_news_response.status_code,
                    "details": free_news_response.text,
                }

        if newsdata_api_key:
            newsdata_response = requests.get(
                "https://newsdata.io/api/1/news",
                params={
                    "apikey": newsdata_api_key,
                    "q": "soccer OR football OR world cup OR premier league OR la liga OR champions league OR mls OR fifa",
                    "category": "sports",
                    "language": "en",
                    "country": "us",
                },
                timeout=30,
            )

            if newsdata_response.ok:
                payload = newsdata_response.json()
                articles = payload.get("results", [])
                filtered_articles = [
                    {
                        "title": article.get("title", ""),
                        "description": article.get("description", ""),
                        "url": article.get("link", ""),
                    }
                    for article in articles
                    if _looks_like_football_article(article)
                ]

                return {"articles": filtered_articles}

            return {
                "error": "News API request failed.",
                "status_code": newsdata_response.status_code,
                "details": newsdata_response.text,
            }

        return {
            "error": "Missing API key. Add FREE_NEWS_API_KEY or NEWSDATA_API_KEY to your .env file or shell environment."
        }

    except requests.RequestException as exc:
        return {
            "error": f"News API request failed: {exc}",
            "status_code": getattr(exc.response, "status_code", None),
        }


# ============ THIS FUNCTION WAS MISSING - NOW ADDED ============
def news_agent(state):
    """
    LangGraph node: Fetch football news articles and populate state.
    """
    news_result = get_news()
    
    if "error" in news_result:
        state["articles"] = []
        return state
    
    state["articles"] = news_result.get("articles", [])
    return state