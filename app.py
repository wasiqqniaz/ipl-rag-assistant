from fastapi import FastAPI
from pydantic import BaseModel
from rag_workflow import run_ipl_query

app = FastAPI()


class QueryRequest(BaseModel):
    query: str


@app.post("/ask")
def ask_ipl_question(payload: QueryRequest):
    answer = run_ipl_query(payload.query)
    return {
        "query": payload.query,
        "answer": answer
    }


# uvicorn app:app --reload --reload-exclude venv
# uvicorn app:app