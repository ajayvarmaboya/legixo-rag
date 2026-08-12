from app.graph import build_graph


if __name__ == "__main__":

    graph = build_graph()

    question =  "What is the capital of France?"

    result = graph.invoke({
        "question": question,
        "retrieved_chunks": [],
        "context": "",
        "answer": "",
        "sources": [],
    })

    print("\nQuestion:")
    print(result["question"])

    print("\nAnswer:")
    print(result["answer"])

    print("\nSources:")

    for source in result["sources"]:
        print(
            f"- {source['source_file']} "
            f"(score={source['score']:.4f})"
        )