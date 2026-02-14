import faiss
import os
import pickle
import numpy as np
from app.rag.embeddings import get_embedding

INDEX_PATH = "faiss_index.bin"
DOCS_PATH = "faiss_docs.pkl"

dimension = 384  # MiniLM dimension

# Load existing index if available
if os.path.exists(INDEX_PATH) and os.path.exists(DOCS_PATH):
    index = faiss.read_index(INDEX_PATH)
    with open(DOCS_PATH, "rb") as f:
        documents = pickle.load(f)
else:
    index = faiss.IndexFlatL2(dimension)
    documents = []

def add_documents(texts):
    global documents

    embeddings = [get_embedding(t) for t in texts]
    index.add(np.array(embeddings).astype("float32"))

    documents.extend(texts)

    # Persist to disk
    faiss.write_index(index, INDEX_PATH)
    with open(DOCS_PATH, "wb") as f:
        pickle.dump(documents, f)

def search(query, k=3):
    if len(documents) == 0:
        return []

    embedding = get_embedding(query)
    D, I = index.search(np.array([embedding]).astype("float32"), k)

    return [documents[i] for i in I[0] if i < len(documents)]
