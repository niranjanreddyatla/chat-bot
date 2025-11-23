# server.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict
import os
import requests

# Read API key from environment variable (set this before running)
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

app = FastAPI()

# Allow browser frontend (index.html) to call this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],      # for development only, restrict in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    user: str
    message: str
    history: List[Dict[str, str]]  # [{"role": "user"/"assistant", "content": "..."}]


@app.post("/chat")
def chat(req: ChatRequest):
    """
    Receives: user message + history
    Sends: request to OpenAI (or any LLM API)
    Returns: assistant reply
    """
    if not OPENAI_API_KEY:
        return {"reply": "Server error: OPENAI_API_KEY not set."}

    system_msg = {
        "role": "system",
        "content": "You are a friendly and helpful AI chatbot."
    }

    messages = [system_msg] + req.history + [
        {"role": "user", "content": req.message}
    ]

    try:
        url = "https://api.openai.com/v1/chat/completions"
        headers = {
            "Authorization": f"Bearer {OPENAI_API_KEY}",
            "Content-Type": "application/json",
        }
        payload = {
            "model": "gpt-4.1-mini",  # or another supported model
            "messages": messages,
            "max_tokens": 300,
            "temperature": 0.4,
        }

        response = requests.post(url, json=payload, headers=headers, timeout=30)
        response.raise_for_status()
        data = response.json()

        reply_text = data["choices"][0]["message"]["content"]
    except Exception as e:
        reply_text = f"Error contacting AI model: {e}"

    return {"reply": reply_text}
