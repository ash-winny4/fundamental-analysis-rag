from main import ask,check
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class AskRequest(BaseModel):
    question: str

@app.post("/ask")
def ask_endpoint(request: AskRequest):
    if not check():
        return {"error": "Collection does not exist. Please ingest data first."}
    else:
        answer = ask(request.question)
        return answer

