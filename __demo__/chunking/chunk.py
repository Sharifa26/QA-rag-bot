import os
import json

os.makedirs("data/chunks", exist_ok=True)

CHUNK_SIZE = 500
OVERLAP = 100


def smart_chunk(text):
    paragraphs = [p.strip() for p in text.split("\n\n") if len(p.strip()) > 30]
    chunks = []
    current = ""

    for para in paragraphs:
        # If adding paragraph still fits
        if len(current) + len(para) <= CHUNK_SIZE:
            current = (current + " " + para).strip()
        else:
            if current:
                chunks.append(current)

            # overlap safely
            overlap_text = current[-OVERLAP:] if len(current) > OVERLAP else current
            current = (overlap_text + " " + para).strip()

    if current:
        chunks.append(current)

    return chunks


def chunk_all_pages():
    cleaned_dir = "data/cleaned"
    pages_dir = "data/pages"
    chunks_dir = "data/chunks"

    for file in os.listdir(cleaned_dir):
        if not file.endswith(".txt"):
            continue

        page_id = file.replace(".txt", "")

        with open(os.path.join(cleaned_dir, file), "r", encoding="utf-8") as f:
            text = f.read()

        if not text or len(text.strip()) < 50:
            print(f"Skipping {file} (not enough text)")
            continue

        with open(os.path.join(pages_dir, page_id + ".json"), "r", encoding="utf-8") as f:
            meta = json.load(f)

        chunk_texts = smart_chunk(text)

        if not chunk_texts:
            print(f"No chunks created for {file}")
            continue

        data = {
            "url": meta["url"],
            "title": meta["title"],
            "chunks": [
                {"id": i, "text": c}
                for i, c in enumerate(chunk_texts)
            ]
        }

        with open(os.path.join(chunks_dir, page_id + ".json"), "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

        print(f"Chunked {file} -> {len(chunk_texts)} chunks")
