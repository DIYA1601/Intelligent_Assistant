from fastapi import FastAPI
from assistant import create_agent

app = FastAPI()
agent = create_agent()

@app.get("/run-agent")
def run_agent(task: str):
    result = agent.run(task)
    return {"result": result}
