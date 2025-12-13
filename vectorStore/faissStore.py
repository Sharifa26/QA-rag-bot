import faiss, json, os, numpy as np

class FaissStore:
    def __init__(self, dim):
        self.index = faiss.IndexFlatL2(dim)
        self.metadata = []

    def add(self, vectors, meta):
        self.index.add(np.array(vectors).astype("float32"))
        self.metadata.extend(meta)

    def save(self):
        os.makedirs("data/faiss", exist_ok=True)
        faiss.write_index(self.index, "data/faiss/index.faiss")
        json.dump(self.metadata, open("data/faiss/metadata.json","w"))

    def load(self):
        self.index = faiss.read_index("data/faiss/index.faiss")
        self.metadata = json.load(open("data/faiss/metadata.json"))

    def search(self, vector, k):
        D, I = self.index.search(np.array([vector]).astype("float32"), k)
        return [self.metadata[i] for i in I[0]]
