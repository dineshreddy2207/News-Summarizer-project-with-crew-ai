from crewai import Crew, Process
from agents import research_agent, summarizer_agent, editor_agent
from tasks import research_task, summary_task, editing_task

crew = Crew(
    agents=[research_agent, summarizer_agent, editor_agent],
    tasks=[research_task, summary_task, editing_task],
    process=Process.sequential,
    verbose=True
)