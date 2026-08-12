from pinecone import Pinecone, ServerlessSpec

from app.config import (
    PINECONE_API_KEY,
    PINECONE_INDEX_NAME,
)


EMBEDDING_DIMENSION = 384


def get_pinecone_client():
    if not PINECONE_API_KEY:
        raise RuntimeError(
            "PINECONE_API_KEY is not set in the environment."
        )

    return Pinecone(api_key=PINECONE_API_KEY)


def get_or_create_index():
    pc = get_pinecone_client()

    existing_indexes = pc.list_indexes().names()

    if PINECONE_INDEX_NAME not in existing_indexes:
        print(
            f"Creating Pinecone index: "
            f"{PINECONE_INDEX_NAME}"
        )

        pc.create_index(
            name=PINECONE_INDEX_NAME,
            dimension=EMBEDDING_DIMENSION,
            metric="cosine",
            spec=ServerlessSpec(
                cloud="aws",
                region="us-east-1",
            ),
        )

    else:
        print(
            f"Pinecone index already exists: "
            f"{PINECONE_INDEX_NAME}"
        )

    return pc.Index(PINECONE_INDEX_NAME)