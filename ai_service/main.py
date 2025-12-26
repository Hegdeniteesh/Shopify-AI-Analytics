from fastapi import FastAPI
from service import process_question

app = FastAPI()

@app.post("/ask")
def ask(data: dict):
    return process_question(data["store_id"], data["question"])
