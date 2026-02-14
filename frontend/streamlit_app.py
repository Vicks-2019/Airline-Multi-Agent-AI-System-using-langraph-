import streamlit as st
import requests

st.title("✈️ Airline Multi-Agent AI")

query = st.text_input("Ask about booking, pricing or policies")

if st.button("Send"):
    try:
        response = requests.post(
            "http://127.0.0.1:8000/chat",
            params={"query": query}
        )

        if response.status_code == 200:
            st.write(response.json().get("response"))
        else:
            st.error(f"Backend error: {response.status_code}")
            st.write(response.text)

    except Exception as e:
        st.error(f"Connection error: {e}")
