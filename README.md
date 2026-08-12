# Legixo RAG — Gen AI Take-Home Assessment

A document-grounded question-answering system using RAG, Pinecone, LangGraph, Groq, and FastAPI.

## Architecture

```text
Documents → Ingestion → Chunking → Embeddings → Pinecone
                                           ↓
Question → Retrieval → Relevance Filter → Context → Groq LLM
                              ↓                    ↓
                           insufficient         Sources
                              ↓                    ↓
                             END                  END
```

## Stack

- Python
- LangGraph
- Pinecone
- Groq API through the OpenAI-compatible client
- Sentence Transformers
- FastAPI
- Pydantic
- python-dotenv

## Project Structure

```text
Legixo_takehome/
├── app/
├── data/
├── docs/
│   ├── langgraph.md
│   └── pinecone.md
├── eval/
│   ├── test_cases.json
│   └── run_eval.py
├── tests/
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

## Setup

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create `.env` using `.env.example` and provide the real `GROQ_API_KEY` and `PINECONE_API_KEY`. Never commit `.env`.

## Configuration

```text
GROQ_API_KEY=
PINECONE_API_KEY=
PINECONE_INDEX_NAME=legixo-rag
PINECONE_NAMESPACE=legixo
CHAT_MODEL=llama-3.3-70b-versatile
EMBEDDING_MODEL=sentence-transformers/multi-qa-MiniLM-L6-cos-v1
TOP_K=5
MAX_RETRIES=1
RELEVANCE_THRESHOLD=0.30
```

The embedding model produces 384-dimensional vectors.

## Ingestion

```bash
python -m app.ingest
```

The pipeline loads the six supplied Markdown documents, creates chunks, generates embeddings, and stores the vectors and source metadata in Pinecone.

## Run the API

```bash
uvicorn app.main:app --reload
```

API:

```text
http://127.0.0.1:8000
```

## POST /ask

Request:

```json
{"question":"What is the notice period?"}
```

Example response:

```json
{
  "answer": "The notice period is 60 days.",
  "citations": [
    {
      "source": "02_employment_agreement_excerpt.md",
      "score": 0.5286
    }
  ]
}
```

Windows cURL:

```cmd
curl -X POST "http://127.0.0.1:8000/ask" -H "Content-Type: application/json" -d "{\"question\":\"What is the notice period?\"}"
```

## Grounded Responses

If the supplied documents do not contain enough relevant information, the system does not answer from outside knowledge.

Example:

```text
Question:
What is the capital of France?

Answer:
The information is not available in the provided documents.

Citations:
[]
```

## LangGraph

```text
START
  ↓
retrieve
  ↓
relevance
  ├── sufficient → build_context → generate → sources → END
  └── insufficient → END
```

See [docs/langgraph.md](docs/langgraph.md).

## Pinecone

Current configuration:

```text
Index: legixo-rag
Namespace: legixo
Dimension: 384
Metric: cosine
```

See [docs/pinecone.md](docs/pinecone.md).

## Evaluation

The self-test contains 12 questions covering the supplied documents and an unanswerable query.

Run:

```bash
python eval/run_eval.py
```

Current result:

```text
Passed: 12/12
Failed: 0/12
Pass rate: 100%
```

## Tests

```bash
python -m tests.test_pinecone
python -m tests.test_llm
python -m tests.test_graph
python eval/run_eval.py
```

## Security

Real API keys belong only in `.env`. The repository should contain `.env.example`, not credentials. `.env`, `.venv`, caches, and compiled Python files should be ignored by Git.

## Scope

The implementation is intentionally limited to the assessment workflow: document ingestion, vector retrieval, relevance filtering, LangGraph orchestration, grounded generation, citations, evaluation, and the `/ask` API.
