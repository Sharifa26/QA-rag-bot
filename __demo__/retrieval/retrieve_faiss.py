from sentence_transformers import SentenceTransformer
from vectorstore.faiss_store import FaissStore
import os

print("Loading embedding model...")
model = SentenceTransformer("all-MiniLM-L6-v2")
print("Model loaded.")

store = FaissStore(dim=384)

try:
    store.load()
    print("FAISS index loaded.")
except Exception as e:
    raise RuntimeError(
        "FAISS index not found. Did you run build_faiss_index()?"
    ) from e


def retrieve(query, top_k=3):
    if not query.strip():
        return []

    query_emb = model.encode(query)

    results = store.search(query_emb, top_k=top_k)
    return results
