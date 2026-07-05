from tools import rag_tool, run_sql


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

    return state