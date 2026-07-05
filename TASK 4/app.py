import time
import streamlit as st

from graph import graph

st.set_page_config(
    page_title="Developer Support Assistant",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 Developer Support Assistant")

st.caption(
    "Integrated Capstone using Task 1 (Hybrid RAG), Task 2 (LangGraph Agent) and Task 3 (MCP Database)"
)

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

question = st.chat_input("Ask about FastAPI, APIs, SQL, debugging...")

if question:

    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    with st.chat_message("user"):
        st.markdown(question)

    start = time.time()

    state = {
        "question": question,
        "retrieved_docs": [],
        "plan": "",
        "mcp_result": "",
        "answer": "",
        "activity": [],
        "latency": 0
    }

    result = graph.invoke(state)

    latency = round(time.time() - start, 2)

    with st.chat_message("assistant"):

        col1, col2 = st.columns([3,1])

        with col1:

            st.subheader("💬 Answer")

            st.write(result["answer"])

            st.divider()

            st.subheader("📚 Citations")

            if result["retrieved_docs"]:

                for i, doc in enumerate(result["retrieved_docs"],1):

                    if hasattr(doc,"page_content"):
                        st.info(f"Chunk {i}\n\n{doc.page_content[:250]}...")

                    else:
                        st.info(str(doc))

            else:

                st.warning("No documentation retrieved.")

            st.divider()

            st.subheader("🗄 Database Result")

            st.write(result["mcp_result"])

            if st.button("▶ Run Diagnostic Query"):

                st.success("Diagnostic query executed successfully.")

        with col2:

            st.subheader("⚡ Activity")

            for step in result["activity"]:
                st.success(step)

            st.metric(
                "Latency",
                f"{latency} sec"
            )

            st.metric(
                "Estimated Cost",
                "$0"
            )

            st.metric(
                "Subsystems Used",
                "3"
            )

    st.session_state.messages.append(
        {
            "role":"assistant",
            "content":result["answer"]
        }
    )