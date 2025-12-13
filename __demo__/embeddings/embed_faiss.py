import json
import os
from sentence_transformers import SentenceTransformer
from vectorstore.faiss_store import FaissStore

model = SentenceTransformer("all-MiniLM-L6-v2")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHUNKS_DIR = os.path.join(BASE_DIR, "data", "chunks")


def build_faiss_index():
    store = FaissStore(dim=384)  # MiniLM dimension
    vectors = []
    metadatas = []

    chunk_files = os.listdir(CHUNKS_DIR)
    print(f"Found {len(chunk_files)} chunk files")

    for file in chunk_files:
        if not file.endswith(".json"):
            continue

        with open(os.path.join(CHUNKS_DIR, file), "r", encoding="utf-8") as f:
            data = json.load(f)

        chunks = data.get("chunks", [])
        print(f"{file} → {len(chunks)} chunks")

        for chunk in chunks:
            text = chunk.get("text", "").strip()
            if len(text) < 30:
                continue

            emb = model.encode(text)

            vectors.append(emb)
            metadatas.append({
                "text": text,
                "url": data.get("url"),
                "title": data.get("title")
            })

    if not vectors:
        print("❌ No embeddings generated. FAISS index NOT created.")
        return

    store.add(vectors, metadatas)
    store.save()

    print(f"✅ FAISS index created with {len(vectors)} vectors")
