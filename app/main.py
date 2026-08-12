from fastapi import FastAPI
from pydantic import BaseModel

from app.graph import build_graph


app = FastAPI(
    title="Legixo RAG API",
    version="1.0.0",
)


graph = build_graph()


class AskRequest(BaseModel):
    question: str


@app.post("/ask")
def ask(request: AskRequest):

    result = graph.invoke({
        "question": request.question,
        "retrieved_chunks": [],
        "context": "",
        "answer": "",
        "sources": [],
    })

    citations = [
        {
            "source": source["source_file"],
            "score": source["score"],
        }
        for source in result["sources"]
    ]

    return {
        "answer": result["answer"],
        "citations": citations,
    }