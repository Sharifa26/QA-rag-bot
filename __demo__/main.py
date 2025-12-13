from crawler.crawl import crawl_website
from extraction.extract import process_all_pages
from chunking.chunk import chunk_all_pages
from embeddings.embed import embed_all_chunks




base_url = "https://huggingface.co/docs/transformers/en/index"

# Crawl the website
#crawl_website(base_url, max_pages=5)

# Extract all pages
#process_all_pages()

# Chunk all pages
#chunk_all_pages()

# Embed all chunks
#embed_all_chunks()
