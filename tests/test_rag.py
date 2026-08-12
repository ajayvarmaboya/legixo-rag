from app.rag import answer_question


if __name__ == "__main__":

    question = "What is the notice period?"

    result = answer_question(
        question
    )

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