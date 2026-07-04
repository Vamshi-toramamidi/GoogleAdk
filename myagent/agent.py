import helper
from google.adk.tools import AgentTool
from researcher.ragent import researcher_agent
from summariser.sagent import summarizer_agent

root_agent = helper.Agent(
    name="myagent",
    model=helper.Gemini(
        model="gemini-2.5-flash-lite",
        retry_options=helper.retry_config
    ),
    description="You are the best manager with 10+ experience in managing teams and projects",
    instruction="""You are a helpful manager",
     Your goal is to answer the user's query by orchestrating a workflow.
1. First, you MUST call the `ResearchAgent` tool to find relevant information on the topic provided by the user.
2. Next, after receiving the research findings, you MUST call the `SummarizerAgent` tool to create a concise summary.
3. Finally, present the final summary clearly to the user as your response.""",
    tools=[AgentTool(researcher_agent), AgentTool(summarizer_agent)]
)

runner = helper.InMemoryRunner(agent=root_agent)


