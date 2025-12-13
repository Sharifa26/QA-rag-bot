from fastapi import FastAPI
from crawler.crawlWebsite import crawlWebsite
from extractor.extractText import processAllPages
from chunker.chunkText import chunkAllPages
from embeddings.buildFaissIndex import buildFaissIndex
from retriever.retrieveChunks import retrieveChunks
from generator.geminiAnswer import generateFromContext, generateFromInternet

app = FastAPI()
answerCache = {}


@app.post("/crawl")
def crawl(data: dict):
    crawlWebsite(data["input"])
    processAllPages()
    chunkAllPages()
    buildFaissIndex()
    return {"status": "success", "message": "Crawling and indexing completed successfully. 🔥"}



@app.post("/ask")
def ask(data: dict):
    question = data["question"].strip()

    results = retrieveChunks(question, topK=2)

    contextText = "\n\n".join(
        r["text"] for r in results if r.get("text")
    )

    # 1️⃣ Try RAG answer
    ragAnswer = generateFromContext(question, contextText)

    # 2️⃣ If context answer NOT found → fallback to internet
    if "CONTEXT_NOT_FOUND" in ragAnswer or len(contextText.strip()) < 50:
        internetAnswer = generateFromInternet(question)
        return {
            "answer": internetAnswer,
            "sources": []   # 🔥 explicitly removed
        }

    # 3️⃣ Otherwise → return RAG answer with sources
    sources = []
    seen = set()
    for r in results:
        url = r.get("url")
        title = r.get("title")
        if url and title and url not in seen:
            seen.add(url)
            sources.append({
                "url": url,
                "title": title
            })

    return {
        "answer": ragAnswer,
        "sources": sources
    }
