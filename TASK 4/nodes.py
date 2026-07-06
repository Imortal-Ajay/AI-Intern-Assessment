from langchain_ollama import ChatOllama
from tools import rag_tool, run_sql

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0,
)

def planner(state):
    state["activity"].append("🧠 Planning")

    state["plan"] = (
        "Retrieve documentation and decide whether a database action is required."
    )

    return state


def rag_node(state):
    state["activity"].append("📚 Retrieving Documentation")

    answer, docs = rag_tool(state["question"])

    state["answer"] = answer
    state["retrieved_docs"] = docs

    return state


def mcp_node(state):
    state["activity"].append("🗄 Running Database Tool")

    question = state["question"].lower()

    if any(word in question for word in ["database", "employee", "salary", "sql", "select"]):
        state["mcp_result"] = run_sql("SELECT * FROM employees")
    else:
        state["mcp_result"] = "No database action required."

    return state


def answer_node(state):
    state["activity"].append("🤖 Generating Final Answer")

    context_docs = "\n\n".join(
        doc.page_content if hasattr(doc, "page_content") else str(doc)
        for doc in state["retrieved_docs"]
    )

    prompt = f"""
You are an intelligent Developer Support Assistant.
Analyze the user's question, the retrieval plan, the retrieved documentation context, and the database query results.
Then, synthesize them into a coherent, helpful, and concise final response.

If a database query was run and returned results, explain the results clearly.
If documentation was retrieved, use it to support your answer and cite the sources.

Question: {state['question']}
Plan: {state['plan']}
Retrieved Docs: {context_docs}
Database Query Result: {state['mcp_result']}

Synthesized Response:
"""
    response = llm.invoke(prompt)
    state["answer"] = response.content.strip()

    return state