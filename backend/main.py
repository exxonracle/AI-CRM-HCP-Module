from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

from agents.langgraph_agent import agent_graph

app = FastAPI(title="AI CRM HCP Module")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    message: str


@app.get("/")
def root():
    return {"message": "AI CRM HCP Backend Running"}


@app.post("/chat")
def chat(request: ChatRequest):

    result = agent_graph.invoke({
        "input": request.message,
        "output": ""
    })

    return {"response": result["output"]}