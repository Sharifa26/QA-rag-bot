import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from retrieval.retrieve_faiss import retrieve

q = input("Ask a question: ")

results = retrieve(q, top_k=3)

print("\nTop Results:\n")
for r in results:
    print("URL:", r["url"])
    print(r["text"][:500])
    print("----")
