from langchain.agents import initialize_agent, Tool
from langchain.chat_models import ChatOpenAI

def create_agent():
    llm = ChatOpenAI(temperature=0)
    tools = [
        Tool(
            name="Email Reader",
            func=lambda x: f"Reading emails for: {x}",
            description="Reads and summarizes emails"
        ),
        Tool(
            name="Task Scheduler",
            func=lambda x: f"Scheduling tasks: {x}",
            description="Schedules tasks and meetings"
        )
    ]
    agent = initialize_agent(tools, llm, agent="zero-shot-react-description", verbose=True)
    return agent

agent = create_agent()
response = agent.run("Check my emails and schedule tasks for today.")
print(response)
