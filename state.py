from typing import TypedDict

class FootballState(TypedDict):
    query: str
    intent: str
    articles: list
    answer: str