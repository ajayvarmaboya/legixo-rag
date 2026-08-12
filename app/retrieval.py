import re

from sentence_transformers import SentenceTransformer

from app.config import (
    PINECONE_NAMESPACE,
    TOP_K,
)
from app.pinecone_client import get_or_create_index


EMBEDDING_MODEL_NAME = (
    "sentence-transformers/multi-qa-MiniLM-L6-cos-v1"
)

_model = None


def get_embedding_model():
    global _model

    if _model is None:
        _model = SentenceTransformer(
            EMBEDDING_MODEL_NAME
        )

    return _model


def tokenize(text: str) -> set[str]:
    return set(
        re.findall(
            r"\b[a-zA-Z0-9]+\b",
            text.lower(),
        )
    )


def lexical_score(
    query: str,
    text: str,
) -> float:

    query_lower = query.lower()
    text_lower = text.lower()

    query_tokens = tokenize(query)
    text_tokens = tokenize(text)

    if not query_tokens:
        return 0.0

    # Basic token overlap
    overlap = query_tokens.intersection(text_tokens)

    token_score = len(overlap) / len(query_tokens)

    # Remove common question words.
    stop_words = {
        "what",
        "is",
        "the",
        "a",
        "an",
        "how",
        "many",
        "much",
        "does",
        "do",
        "did",
        "are",
        "was",
        "were",
        "for",
        "of",
        "to",
        "in",
        "on",
    }

    meaningful_words = [
        word
        for word in query_tokens
        if word not in stop_words
    ]

    # Check whether the meaningful words form
    # an exact phrase in the document.
    if len(meaningful_words) >= 2:

        # Preserve query order for phrase matching.
        ordered_words = [
            word
            for word in re.findall(
                r"\b[a-zA-Z0-9]+\b",
                query_lower,
            )
            if word not in stop_words
        ]

        for i in range(len(ordered_words) - 1):

            phrase = (
                f"{ordered_words[i]} "
                f"{ordered_words[i + 1]}"
            )

            if phrase in text_lower:
                return 1.0

    return token_score


def retrieve(
    query: str,
    top_k: int = TOP_K,
):

    model = get_embedding_model()

    query_embedding = model.encode(
        query,
        normalize_embeddings=True,
    ).tolist()

    index = get_or_create_index()

    results = index.query(
        namespace=PINECONE_NAMESPACE,
        vector=query_embedding,
        top_k=max(top_k, 5),
        include_metadata=True,
    )

    reranked = []

    for match in results.matches:

        text = match.metadata.get(
            "text",
            "",
        )

        semantic_score = float(
            match.score
        )

        keyword_score = lexical_score(
            query,
            text,
        )

        combined_score = (
            0.65 * semantic_score
            + 0.35 * keyword_score
        )

        reranked.append({
            "id": match.id,
            "semantic_score": semantic_score,
            "keyword_score": keyword_score,
            "combined_score": combined_score,
            "metadata": match.metadata,
        })

    reranked.sort(
        key=lambda item: item["combined_score"],
        reverse=True,
    )

    return reranked[:top_k]