from google.adk.agents.llm_agent import Agent

summarizer_agent = Agent(
    name="Summarizer",
    model="gemini-2.5-flash-lite",
    instruction="""Read the provided research findings: {research_findings}
Create a concise summary as a bulleted list with 3-5 key points.""",
    output_key="final_summary",
)