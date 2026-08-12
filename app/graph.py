from typing import TypedDict

from langgraph import graph
from langgraph.graph import StateGraph, START, END
from app.validation import filter_relevant_chunks
from app.retrieval import retrieve
from app.rag import build_context
from app.llm import generate_answer


class RAGState(TypedDict):
    question: str
    retrieved_chunks: list[dict]
    context: str
    answer: str
    sources: list[dict]


def retrieve_node(state: RAGState):
    results = retrieve(
        state["question"],
        top_k=5,
    )

    return {
        "retrieved_chunks": results
    }
def relevance_node(state: RAGState):

    relevant = filter_relevant_chunks(
        state["retrieved_chunks"]
    )

    return {
        "retrieved_chunks": relevant
    }



def relevance_router(state: RAGState):
    if not state["retrieved_chunks"]:
        return "insufficient"

    return "sufficient"

def build_context_node(state: RAGState):
    context = build_context(
        state["retrieved_chunks"]
    )

    return {
        "context": context
    }


def generate_node(state: RAGState):
    answer = generate_answer(
        state["question"],
        state["context"],
    )

    return {
        "answer": answer
    }


def source_node(state: RAGState):
    sources = []

    for result in state["retrieved_chunks"]:

        metadata = result["metadata"]

        sources.append({
            "source_file": metadata.get(
                "source_file"
            ),
            "score": result["combined_score"],
        })

    return {
        "sources": sources
    }


def build_graph():

    graph = StateGraph(RAGState)

    graph.add_node(
        "retrieve",
        retrieve_node,
    )

    graph.add_node(
        "relevance",
        relevance_node,
    )

    graph.add_node(
        "build_context",
        build_context_node,
    )

    graph.add_node(
        "generate",
        generate_node,
    )

    graph.add_node(
        "sources",
        source_node,
    )

    graph.add_edge(
        START,
        "retrieve",
    )

    graph.add_edge(
        "retrieve",
        "relevance",
    )

    graph.add_conditional_edges(
        "relevance",
        relevance_router,
        {
            "sufficient": "build_context",
            "insufficient": END,
        },
    )

    graph.add_edge(
        "build_context",
        "generate",
    )

    graph.add_edge(
        "generate",
        "sources",
    )

    graph.add_edge(
        "sources",
        END,
    )

    return graph.compile()