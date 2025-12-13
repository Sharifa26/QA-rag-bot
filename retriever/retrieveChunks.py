from sentence_transformers import SentenceTransformer
from vectorStore.faissStore import FaissStore
import os

model = SentenceTransformer("all-MiniLM-L6-v2")

store = None 


def getStore():
    global store
    if store is None:
        if not os.path.exists("data/faiss/index.faiss"):
            raise RuntimeError("FAISS index not found. Call /crawl first.")
        store = FaissStore(dim=384)
        store.load()
    return store


def retrieveChunks(query, topK=1, maxChars=500):
    queryVector = model.encode(query)
    faissStore = getStore()
    results = faissStore.search(queryVector, topK)

    trimmedResults = []
    for r in results:
        trimmedResults.append({
            "text": r["text"][:maxChars] + "...",
            "url": r.get("url"),
            "title": r.get("title")
        })

    return trimmedResults

