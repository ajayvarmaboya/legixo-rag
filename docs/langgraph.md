# LangGraph Workflow

## Purpose

LangGraph orchestrates the RAG question-answering workflow and controls whether the retrieved information is sufficient to continue to generation.

## Graph

```text
START
  ↓
retrieve
  ↓
relevance
  ├── sufficient → build_context → generate → sources → END
  └── insufficient → END
```

## State

```python
class RAGState(TypedDict):
    question: str
    retrieved_chunks: list[dict]
    context: str
    answer: str
    sources: list[dict]
```

## Nodes

### `retrieve`

Calls the retrieval layer using the user's question and retrieves the top candidates.

```python
results = retrieve(
    state["question"],
    top_k=5,
)
```

### `relevance`

Applies the relevance filtering logic to the retrieved chunks.

```python
relevant = filter_relevant_chunks(
    state["retrieved_chunks"]
)
```

The configured threshold is:

```text
RELEVANCE_THRESHOLD=0.30
```

### `relevance_router`

Checks whether relevant chunks remain.

```python
if not state["retrieved_chunks"]:
    return "insufficient"

return "sufficient"
```

Routing:

```text
sufficient   → build_context
insufficient → END
```

This prevents weak retrieval results from being sent to the LLM.

### `build_context`

Combines the relevant chunks into the context supplied to the model.

### `generate`

Calls the LLM with the question and retrieved context.

The answer is generated from the supplied document context.

### `sources`

Extracts source metadata and the combined relevance score for the returned citations.

Each citation contains:

```text
source_file
score
```

## Successful Path

```text
Question
   ↓
Retrieve
   ↓
Relevance check
   ↓
Relevant chunks
   ↓
Build context
   ↓
Generate
   ↓
Sources
   ↓
END
```

Example:

```text
Question:
What is the notice period?

Answer:
The notice period is 60 days.
```

## Insufficient Context Path

```text
Question
   ↓
Retrieve
   ↓
Relevance check
   ↓
No sufficiently relevant chunks
   ↓
END
```

The API returns:

```text
The information is not available in the provided documents.
```

with no citations.

## Configuration

```text
TOP_K=5
RELEVANCE_THRESHOLD=0.30
MAX_RETRIES=1
```

The current graph uses the relevance branch to terminate the insufficient-context path rather than generating an unsupported answer.
