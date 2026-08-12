# Pinecone Setup and Ingestion

## Purpose

Pinecone is the vector database used to store document embeddings and retrieve relevant chunks for the RAG workflow.

## Index Configuration

```text
Index: legixo-rag
Namespace: legixo
Dimension: 384
Metric: cosine
```

The embedding model is:

```text
sentence-transformers/multi-qa-MiniLM-L6-cos-v1
```

It produces 384-dimensional vectors, so the Pinecone index uses dimension 384.

## Environment Variables

```text
PINECONE_API_KEY=
PINECONE_INDEX_NAME=legixo-rag
PINECONE_NAMESPACE=legixo
```

The real API key must never be committed.

## Index Creation and Reuse

The Pinecone client checks whether the configured index exists.

If it does not exist, it creates the index using the configured dimension and cosine metric.

If it already exists, the existing index is reused.

Typical output:

```text
Pinecone index already exists: legixo-rag
```

This allows repeated runs without manually recreating the index.

## Ingestion

Run:

```bash
python -m app.ingest
```

Flow:

```text
Markdown documents
       ↓
Document loading
       ↓
Chunking
       ↓
Embedding generation
       ↓
Pinecone upsert
```

The current corpus contains six supplied Markdown documents.

Current ingestion output:

```text
Documents loaded: 6
Chunks created: 6
```

## Stored Metadata

Each vector is associated with metadata used by retrieval and citations, including:

```text
chunk_id
source_file
text
```

The `source_file` value identifies the supplied document supporting the result.

## Retrieval

```text
Question
   ↓
Query embedding
   ↓
Pinecone similarity search
   ↓
Candidate chunks
   ↓
Semantic + lexical ranking
   ↓
Relevance filtering
```

Current configuration:

```text
TOP_K=5
RELEVANCE_THRESHOLD=0.30
```

## Verification

Test Pinecone connectivity with:

```bash
python -m tests.test_pinecone
```

Expected behavior after index creation:

```text
Pinecone index already exists: legixo-rag
Pinecone connection successful
```

## Reproducibility

1. Create and activate `.venv`.
2. Install `requirements.txt`.
3. Configure `PINECONE_API_KEY`.
4. Configure the index and namespace.
5. Run:

```bash
python -m app.ingest
```

6. Verify:

```bash
python -m tests.test_pinecone
```
