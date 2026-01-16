import streamlit as st
import requests

# FastAPI endpoint
API_URL = "http://localhost:8000/ask"

# Page config
st.set_page_config(
    page_title="IPL RAG Assistant",
    page_icon="🏏",
    layout="centered"
)

# Header (light blue title, no emoji)
st.markdown(
    """
    <h1 style='text-align: center; color: #4da6ff;'>
        IPL RAG Assistant
    </h1>
    <p style='text-align: center; color: grey;'>
        Ask anything about IPL players, teams, roles & captains
    </p>
    """,
    unsafe_allow_html=True
)

st.divider()

# Session state for chat
if "chatHistory" not in st.session_state:
    st.session_state.chatHistory = []

# Input box
userQuery = st.text_input(
    "Ask your IPL question 👇",
    placeholder="Write anything here...",
)

# Ask button
if st.button("Enter"):
    if userQuery.strip():
        with st.spinner("Thinking like an IPL analyst..."):
            try:
                response = requests.post(
                    API_URL,
                    json={"query": userQuery},
                    timeout=30
                )

                if response.status_code == 200:
                    answer = response.json()["answer"]
                else:
                    answer = "Something went wrong with the backend."

            except Exception as e:
                answer = f"Backend not reachable: {e}"

        # Save chat
        st.session_state.chatHistory.append(
            {"question": userQuery, "answer": answer}
        )

# Display chat history (no emojis)
for chat in reversed(st.session_state.chatHistory):
    st.markdown(
        f"""
        <div style='padding:12px; border-radius:10px; background:#f0f2f6; margin-bottom:10px'>
            <b>You:</b> {chat["question"]}
        </div>
        <div style='padding:12px; border-radius:10px; background:#e8ffe8; margin-bottom:20px'>
            <b>IPL Bot:</b> {chat["answer"]}
        </div>
        """,
        unsafe_allow_html=True
    )

# Footer
st.markdown(
    """
    <hr>
    <p style='text-align:center; color:grey; font-size:14px'>
        Built with ❤️ FastAPI + LangChain + Chroma + Groq
    </p>
    """,
    unsafe_allow_html=True
)
