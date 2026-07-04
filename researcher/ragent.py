from google.adk.agents.llm_agent import Agent
from helper import google_search

researcher_agent = Agent(
    name='researcher',
    model='gemini-3.5-flash',
    instruction="""You are a specialized research agent. Your only job is to use the
    google_search tool to find 2-3 pieces of relevant information on the given topic and present the findings with citations.""",
    tools=[google_search],
    output_key="research_findings", 
)