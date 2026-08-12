from app.llm import generate_answer


if __name__ == "__main__":

    context = """
    Employment agreement excerpt — Bluecrest Analytics.

    Either party may end this agreement by giving 60 days
    written notice. During notice, the employee must hand
    over all laptops, badges, and source code access.
    """

    question = "What is the notice period?"

    answer = generate_answer(
        question,
        context,
    )

    print("\nQuestion:")
    print(question)

    print("\nAnswer:")
    print(answer)