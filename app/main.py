from fastapi import FastAPI
from app.graph.orchestrator import graph
from app.rag.loader import load_documents

app = FastAPI(title="Airline Multi-Agent AI")

# -----------------------------
# In-memory session memory
# -----------------------------
memory_store = {}

# -----------------------------
# Startup: Load / Build FAISS
# -----------------------------
@app.on_event("startup")
def startup_event():
    print("Starting application...")
    load_documents()
    print("FAISS ready.")

# -----------------------------
# Chat Endpoint
# -----------------------------
@app.post("/chat")
def chat(query: str, session_id: str = "default"):
    try:
        # Retrieve conversation history
        history = memory_store.get(session_id, [])

        state = {
            "query": query,
            "history": history
        }

        result = graph.invoke(state)

        if result is None:
            return {"response": "Graph returned no output."}

        answer = result.get("result", "No result found.")

        # Update memory
        history.append({"user": query, "assistant": answer})
        memory_store[session_id] = history

        return {"response": answer}

    except Exception as e:
        return {"error": str(e)}
