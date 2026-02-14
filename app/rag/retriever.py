from app.rag.vector_store import search

def retrieve(query, k=3):
    return search(query, k)
