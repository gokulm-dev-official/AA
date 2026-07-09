from fastapi import FastAPI

from pydantic import BaseModel

from fastapi.middleware.cors import CORSMiddleware

from langchain_ollama import ChatOllama


app = FastAPI()


# CORS FIX
app.add_middleware(
    CORSMiddleware,

    allow_origins=["*"],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"],
)


# LLM
llm = ChatOllama(
    model="llama3.2:3b"
)


# Request Schema
class ChatRequest(BaseModel):

    message: str


# Home Route
@app.get("/")
def home():

    return {
        "message": "Backend Running"
    }


# Chat Route
@app.post("/chat")
def chat(request: ChatRequest):

    response = llm.invoke(request.message)

    return {
        "response": response.content
    }