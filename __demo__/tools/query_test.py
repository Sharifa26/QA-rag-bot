import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from retrieval.retrieve import retrieve

print("\n=== RAG Query Test ===\n")

query = input("Enter your question: ")

results = retrieve(query, top_k=5)

print("\nTop results:\n")

for i, r in enumerate(results, 1):
    print(f"{i}. score={r['score']:.4f} | {r['url']}")
    print(r["text"][:300].replace("\n", " "))
    print("----\n")
