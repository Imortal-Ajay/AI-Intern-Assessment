from langgraph.graph import StateGraph, END
from state import AgentState
from nodes import planner, rag_node, mcp_node, answer_node

workflow = StateGraph(AgentState)

workflow.add_node("planner", planner)
workflow.add_node("rag", rag_node)
workflow.add_node("mcp", mcp_node)
workflow.add_node("answer", answer_node)

workflow.set_entry_point("planner")

workflow.add_edge("planner", "rag")
workflow.add_edge("rag", "mcp")
workflow.add_edge("mcp", "answer")
workflow.add_edge("answer", END)

graph = workflow.compile()