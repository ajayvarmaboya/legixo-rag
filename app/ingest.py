from pathlib import Path

from sentence_transformers import SentenceTransformer

from app.pinecone_client import get_or_create_index
from app.config import PINECONE_NAMESPACE


CORPUS_DIR = Path("data")

EMBEDDING_MODEL_NAME = "sentence-transformers/multi-qa-MiniLM-L6-cos-v1"


def load_documents():
    documents = []

    for file_path in sorted(CORPUS_DIR.glob("*.md")):
        text = file_path.read_text(encoding="utf-8")

        documents.append({
            "source_file": file_path.name,
            "text": text,
        })

    return documents


def chunk_documents(documents):
    from langchain_text_splitters import RecursiveCharacterTextSplitter

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=100,
    )

    chunks = []

    for document in documents:
        split_texts = splitter.split_text(document["text"])

        for index, text in enumerate(split_texts):
            chunks.append({
                "chunk_id": (
                    f"{Path(document['source_file']).stem}"
                    f"-chunk-{index:04d}"
                ),
                "source_file": document["source_file"],
                "text": text,
            })

    return chunks


def ingest_chunks(chunks):
    print("Loading embedding model...")

    model = SentenceTransformer(
        EMBEDDING_MODEL_NAME
    )

    texts = [
        chunk["text"]
        for chunk in chunks
    ]

    print(f"Generating embeddings for {len(texts)} chunks...")

    embeddings = model.encode(
        texts,
        normalize_embeddings=True,
    )

    index = get_or_create_index()

    vectors = []

    for chunk, embedding in zip(chunks, embeddings):
        vectors.append({
            "id": chunk["chunk_id"],
            "values": embedding.tolist(),
            "metadata": {
                "chunk_id": chunk["chunk_id"],
                "source_file": chunk["source_file"],
                "text": chunk["text"],
            },
        })

    print(f"Upserting {len(vectors)} vectors...")

    index.upsert(
        vectors=vectors,
        namespace=PINECONE_NAMESPACE,
    )

    print("Ingestion completed successfully.")


if __name__ == "__main__":
    documents = load_documents()

    print(f"Documents loaded: {len(documents)}")

    chunks = chunk_documents(documents)

    print(f"Chunks created: {len(chunks)}")

    ingest_chunks(chunks)