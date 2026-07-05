import streamlit as st
from src.generator import ask

st.set_page_config(
    page_title="FastAPI Documentation Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 FastAPI Documentation Assistant")

# -------------------------------
# Session State
# -------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

# -------------------------------
# Sidebar
# -------------------------------

with st.sidebar:

    st.header("⚙ Retrieval Settings")

    retrieval_mode = st.selectbox(
        "Retrieval Mode",
        [
            "Hybrid + Reranker",
            "Vector Only"
        ]
    )

    st.divider()

    st.header("Retrieved Chunks")

# -------------------------------
# Display Chat
# -------------------------------

for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# -------------------------------
# User Input
# -------------------------------

question = st.chat_input("Ask anything about FastAPI...")

if question:

    st.session_state.messages.append(
        {
            "role":"user",
            "content":question
        }
    )

    with st.chat_message("user"):
        st.markdown(question)

    with st.spinner("Searching documentation..."):

        answer, docs, rewritten_query, citations = ask(
    question,
    retrieval_mode
)

    response = answer

    response += "\n\n---\n### 📚 Sources\n"

    unique = []

    for c in citations:

        if c not in unique:

            unique.append(c)

            response += f"- `{c}`\n"

    st.session_state.messages.append(
        {
            "role":"assistant",
            "content":response
        }
    )

    with st.chat_message("assistant"):
        st.markdown(response)

    with st.sidebar:

        st.divider()

        st.subheader("🔍 Rewritten Query")

        st.code(rewritten_query)

        st.divider()

        st.subheader("Retrieved Chunks")

        for i, doc in enumerate(docs,1):

            with st.expander(f"Chunk {i}"):

                st.caption(
                    doc.metadata.get(
                        "source",
                        "Unknown"
                    )
                )

                st.write(
                    doc.page_content[:900]
                )