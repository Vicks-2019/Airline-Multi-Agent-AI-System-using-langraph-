from google import genai
from app.config import GEMINI_API_KEY
from app.rag.retriever import retrieve

# ✅ Create client globally
client = genai.Client(
    api_key=GEMINI_API_KEY,
    vertexai=False
)

def support_agent(state):
    query = state.get("query", "")
    history = state.get("history", [])

    docs = retrieve(query)
    context = "\n".join(docs)

    # Format memory
    conversation = ""
    for turn in history:
        conversation += f"User: {turn['user']}\nAssistant: {turn['assistant']}\n"

    prompt = f"""
    You are an airline support assistant.

    Conversation so far:
    {conversation}

    Use the policy context below to answer the latest question.

    Policy Context:
    {context}

    Latest Question:
    {query}
    """

    response = client.models.generate_content(
        model="models/gemini-2.5-flash",
        contents=prompt
    )

    return {**state, "result": response.text}
