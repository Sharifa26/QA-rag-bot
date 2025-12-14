from sentence_transformers import SentenceTransformer
from vectorStore.faissStore import FaissStore
import json, os, shutil

model = SentenceTransformer("all-MiniLM-L6-v2")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHUNKS_DIR = os.path.join(BASE_DIR, "data", "chunks")

#  BUILD FAISS INDEX
def buildFaissIndex():
    store = FaissStore(dim=384)

    if os.path.exists("data/faiss/index.faiss"):
        store.load()  

    vectors, meta = [], []

    for file in os.listdir(CHUNKS_DIR):
        with open(os.path.join(CHUNKS_DIR, file), encoding="utf-8") as f:
            data = json.load(f)

        if "url" not in data or "title" not in data:
            print(f"Skipping invalid chunk file: {file}")
            continue

        for text in data["chunks"]:
            vectors.append(model.encode(text))
            meta.append({
                "text": text,
                "url": data["url"],
                "title": data["title"]
            })


    store.add(vectors, meta)
    store.save()
    print(f"✅ FAISS index built with {len(vectors)} chunks")


    # ✅ CLEANUP AFTER INDEXING
    shutil.rmtree("data/pages")
    shutil.rmtree("data/cleaned")
