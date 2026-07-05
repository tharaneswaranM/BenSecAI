from fastapi import FastAPI
from pydantic import BaseModel

from llm import ask_llm

app = FastAPI(title="BenSec AI")

class ChatRequest(BaseModel):
    message: str


@app.post("/chat")
def chat(req: ChatRequest):

    answer = ask_llm(req.message)

    return {
        "answer": answer
    }