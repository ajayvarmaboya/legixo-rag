from openai import OpenAI

from app.config import GROQ_API_KEY, CHAT_MODEL


def get_groq_client():
    if not GROQ_API_KEY:
        raise RuntimeError(
            "GROQ_API_KEY is not set in the environment."
        )

    return OpenAI(
        api_key=GROQ_API_KEY,
        base_url="https://api.groq.com/openai/v1",
    )


def generate_answer(
    question: str,
    context: str,
) -> str:

    client = get_groq_client()

    response = client.chat.completions.create(
        model=CHAT_MODEL,
        temperature=0,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a document-grounded Q&A assistant.\n\n"
                    "Answer ONLY using the provided context.\n"
                    "Do not use outside knowledge.\n"
                    "If the context does not contain enough "
                    "information to answer the question, say "
                    "that the information is not available "
                    "in the provided documents."
                ),
            },
            {
                "role": "user",
                "content": (
                    f"Context:\n\n{context}\n\n"
                    f"Question:\n{question}"
                ),
            },
        ],
    )

    return response.choices[0].message.content