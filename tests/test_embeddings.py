from sentence_transformers import SentenceTransformer


model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

text = "What is the notice period?"

vector = model.encode(
    text,
    normalize_embeddings=True
)

print("Embedding generated successfully")
print("Vector dimension:", len(vector))
print("First 5 values:", vector[:5])