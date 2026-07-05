import streamlit as st

from graph import app

st.set_page_config(
    page_title="AI Research Assistant",
    layout="wide",
)

st.title("🔍 AI Research Assistant")

question = st.text_input(
    "Ask anything..."
)

if st.button("Research"):

    state = {
        "question": question,
        "plan": "",
        "web_results": "",
        "rag_results": "",
        "answer": "",
        "steps": [],
    }

    result = app.invoke(state)

    st.subheader("Answer")

    st.write(result["answer"])

    st.divider()

    st.subheader("Execution Steps")

    for step in result["steps"]:
        st.success(step)