import os
import json
import numpy as np
from sentence_transformers import SentenceTransformer

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EMBED_FILE = os.path.join(BASE_DIR, "data", "vectors", "embeddings.json")

print("Loading embeddings from:", EMBED_FILE)


model = SentenceTransformer("all-MiniLM-L6-v2")


def embed_query(text):
    return np.array(model.encode(text), dtype=np.float32)


def load_embeddings():
    if not os.path.exists(EMBED_FILE):
        return []

    with open(EMBED_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)

    for item in data:
        item["embedding_np"] = np.array(item["embedding"], dtype=np.float32)

    return data


def cosine_similarity(a, b):
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))


def retrieve(query, top_k=3):
    query_emb = embed_query(query)
    items = load_embeddings()
    if not items:
        print("No embeddings found!")
        return []

    scored = []
    for item in items:
        score = cosine_similarity(query_emb, item["embedding_np"])
        scored.append((score, item))

    # Add this debug print
    print("\nRAW SIMILARITY SCORES:")
    for s, it in scored[:10]:
        print(f"{it['id']}  score={s}")

    scored.sort(key=lambda x: x[0], reverse=True)
    top = scored[:top_k]

    results = []
    for score, item in top:
        results.append({
            "score": score,
            "text": item["text"],
            "url": item["url"],
            "title": item["title"]
        })

    return results
