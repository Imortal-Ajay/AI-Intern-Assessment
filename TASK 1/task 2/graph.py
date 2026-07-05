from langgraph.graph import StateGraph, END

from state import AgentState
from nodes import planner, web_node, rag_node, answer_node


# -----------------------------
# Conditional Router
# -----------------------------
def router(state):

    question = state["question"].lower()

    keywords = [
        "fastapi",
        "api",
        "endpoint",
        "dependency",
        "request",
        "response",
        "query",
        "path",
        "pydantic",
    ]

    if any(word in question for word in keywords):
        return "rag"

    return "web"


# -----------------------------
# Build Graph
# -----------------------------
graph = StateGraph(AgentState)

graph.add_node("planner", planner)
graph.add_node("web", web_node)
graph.add_node("rag", rag_node)
graph.add_node("answer", answer_node)

graph.set_entry_point("planner")

graph.add_conditional_edges(
    "planner",
    router,
    {
        "web": "web",
        "rag": "rag",
    },
)

graph.add_edge("web", "answer")
graph.add_edge("rag", "answer")

graph.add_edge("answer", END)

app = graph.compile()