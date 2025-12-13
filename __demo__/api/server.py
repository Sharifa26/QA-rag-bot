from fastapi import FastAPI
from pydantic import BaseModel
import re
import os
import json

from crawler.crawl import crawl_website
from extraction.extract import process_all_pages
from chunking.chunk import chunk_all_pages
from embeddings.embed_faiss import build_faiss_index

app = FastAPI()


class CrawlRequest(BaseModel):
    input: str


def is_url(text: str):
    return re.match(r"https?://", text)


@app.post("/crawl")
def crawl_endpoint(req: CrawlRequest):
    user_input = req.input.strip()

    # Case 1: URL → crawl website
    if is_url(user_input):
        crawl_website(user_input, max_pages=20)

    # Case 2: Plain text → save as single page
    else:
        os.makedirs("data/pages", exist_ok=True)
        with open("data/pages/manual.json", "w", encoding="utf-8") as f:
            json.dump({
                "url": "manual_input",
                "title": "Manual Input",
                "html": f"<p>{user_input}</p>"
            }, f)

    # Run pipeline
    process_all_pages()
    chunk_all_pages()
    build_faiss_index()

    return {
        "status": "success",
        "message": "Data crawled and indexed into vector DB"
    }
