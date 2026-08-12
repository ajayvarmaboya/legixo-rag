from openai import OpenAI

from app.config import (
    GROQ_API_KEY,
    EMBEDDING_MODEL,
)


def get_embedding_client():
    if not GROQ_API_KEY:
        raise RuntimeError(
            "GROQ_API_KEY is not set in the environment."
        )

    return OpenAI(
        api_key=GROQ_API_KEY,
        base_url="https://api.groq.com/openai/v1",
    )


def embed_texts(texts: list[str]) -> list[list[float]]:
    client = get_embedding_client()

    response = client.embeddings.create(
        model=EMBEDDING_MODEL,
        input=texts,
    )

    return [
        item.embedding
        for item in response.data
    ]


def embed_query(text: str) -> list[float]:
    return embed_texts([text])[0]