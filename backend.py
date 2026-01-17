from fastapi import FastAPI
from pydantic import BaseModel
from ai_agent import analyze_sentiment, take_action

# FastAPI instance MUST be named 'app'
app = FastAPI(title="Agentic AI Customer Support API")

class Message(BaseModel):
    customer_id: int
    text: str

@app.post("/chat")
def chat(message: Message):
    sentiment = analyze_sentiment(message.text)
    response = take_action(message.customer_id, sentiment)
    return {"sentiment": sentiment, "response": response}

@app.get("/")
def root():
    return {"message": "✅ Agentic AI Customer Support API is running!"}

@app.post("/chat")
def chat(message: Message):
    print("Received message:", message.text)
    sentiment = analyze_sentiment(message.text)
    print("Sentiment:", sentiment)
    response = take_action(message.customer_id, sentiment)
    print("Response:", response)
    return {"sentiment": sentiment, "response": response}
