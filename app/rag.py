from app.retrieval import retrieve
from app.llm import generate_answer


def build_context(results: list[dict]) -> str:
    context_parts = []

    for result in results:
        metadata = result["metadata"]

        source = metadata.get(
            "source_file",
            "unknown",
        )

        text = metadata.get(
            "text",
            "",
        )

        context_parts.append(
            f"Source: {source}\n"
            f"{text}"
        )

    return "\n\n---\n\n".join(
        context_parts
    )


def answer_question(
    question: str,
) -> dict:

    results = retrieve(
        question,
        top_k=5,
    )

    context = build_context(results)

    answer = generate_answer(
        question,
        context,
    )

    sources = []

    for result in results:

        metadata = result["metadata"]

        sources.append({
            "source_file": metadata.get(
                "source_file"
            ),
            "score": result[
                "combined_score"
            ],
        })

    return {
        "question": question,
        "answer": answer,
        "sources": sources,
    }