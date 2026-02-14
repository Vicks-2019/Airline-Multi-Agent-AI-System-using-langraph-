import os
from app.rag.vector_store import add_documents

POLICY_PATH = "policy_docs.txt"

def load_documents():
    if not os.path.exists(POLICY_PATH):
        print("No policy file found.")
        return

    with open(POLICY_PATH, "r", encoding="utf-8") as f:
        text = f.read()

    # Simple paragraph split
    chunks = [chunk.strip() for chunk in text.split("\n\n") if chunk.strip()]

    add_documents(chunks)

    print("Documents indexed successfully.")
