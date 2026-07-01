from crewai import Task
from agents import research_agent, summarizer_agent, editor_agent

research_task = Task(description="""    

You are a news researcher.Search and analyze the latest news about this topic:{topic}

Return:
- Headline
- Key facts
- Summary points
""",
    expected_output="Structured news data",
    agent=research_agent
)

summary_task = Task(description="""Using the news data below:{topic}
Write a clean 100-word summary.
""",
    expected_output="News summary",
    agent=summarizer_agent
)

editing_task = Task(description="""Improve this news summary:{topic}
Fix grammar, improve clarity, and format it nicely.
""",
    expected_output="Final polished article",
    agent=editor_agent
)