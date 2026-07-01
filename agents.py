from crewai import Agent
from duckduckgo_search import DDGS

def search_news(query: str):
    results = DDGS().text(query, max_results=5)
    return "\n".join([f"{r['title']} - {r['href']}" for r in results])

research_agent = Agent(
    role="News Researcher",
    goal="Find latest real-time news from internet",
    backstory="You are a journalist who finds current news using web search.",
    allow_delegation=False,
    verbose=True
)

summarizer_agent = Agent(
    role="News Summarizer",
    goal="Summarize news clearly and concisely",
    backstory="Expert at short news writing",
    allow_delegation=False,
    verbose=True
)

editor_agent = Agent(
    role="Editor",
    goal="Improve grammar and readability",
    backstory="Professional editor",
    allow_delegation=False,
    verbose=True
)