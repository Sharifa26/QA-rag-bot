import os, json

CHUNK_SIZE = 500
OVERLAP = 100

def chunkText(text):
    words = text.split()
    chunks = []
    start = 0

    while start < len(words):
        end = start + CHUNK_SIZE
        chunk = " ".join(words[start:end])
        chunks.append(chunk)
        start = end - OVERLAP

    return chunks


def chunkAllPages():
    os.makedirs("data/chunks", exist_ok=True)

    for file in os.listdir("data/cleaned"):
        if not file.endswith(".txt"):
            continue

        pageId = file.replace(".txt", "")

        with open(f"data/pages/{pageId}.json", encoding="utf-8") as metaFile:
            meta = json.load(metaFile)

        with open(f"data/cleaned/{file}", encoding="utf-8") as f:
            text = f.read()

        chunks = chunkText(text)

        with open(f"data/chunks/{pageId}.json", "w", encoding="utf-8") as out:
            json.dump({
                "url": meta["url"],
                "title": meta["title"],
                "chunks": chunks
            }, out, indent=2)

        print(f"Chunked {file} → {len(chunks)} chunks")
