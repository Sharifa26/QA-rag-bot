import os
import json
import numpy as np
from sentence_transformers import SentenceTransformer


os.makedirs("data/vectors", exist_ok=True)
EMBED_FILE = "data/vectors/embeddings.json"

# Load HF embedding model once
model = SentenceTransformer("all-MiniLM-L6-v2")


def embed_text(text):
    """Return embedding as a list of floats."""
    emb = model.encode(text)
    return emb.tolist()


def embed_all_chunks():
    chunks_folder = "data/chunks"
    all_embeddings = []

    # Load existing embeddings if file exists
    if os.path.exists(EMBED_FILE):
        with open(EMBED_FILE, "r", encoding="utf-8") as f:
            try:
                all_embeddings = json.load(f)
            except:
                all_embeddings = []

    existing_ids = {item["id"] for item in all_embeddings}

    for file in os.listdir(chunks_folder):
        if not file.endswith(".json"):
            continue

        with open(os.path.join(chunks_folder, file), "r", encoding="utf-8") as f:
            chunk_data = json.load(f)

        url = chunk_data["url"]
        title = chunk_data["title"]
        chunks = chunk_data["chunks"]

        print(f"Processing chunks from {file}...")

        for chunk in chunks:
            chunk_id = f"{file}_chunk_{chunk['id']}"
            text = chunk["text"].strip()

            if not text or chunk_id in existing_ids:
                continue

            vector = embed_text(text)

            record = {
                "id": chunk_id,
                "embedding": vector,
                "text": text,
                "url": url,
                "title": title,
                "chunk_id": chunk["id"]
            }

            all_embeddings.append(record)
            existing_ids.add(chunk_id)

            #print(f"  Embedded {chunk_id}")

    # Save embeddings
    with open(EMBED_FILE, "w", encoding="utf-8") as f:
        json.dump(all_embeddings, f)

    print("\nAll embeddings saved to data/vectors/embeddings.json")
