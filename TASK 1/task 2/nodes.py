from langchain_ollama import ChatOllama
from tools import web_search, rag_search

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)


def planner(state):

    question = state["question"]

    banned = [
        "hack",
        "malware",
        "virus",
        "exploit",
        "steal",
        "password",
        "illegal"
    ]

    if any(word in question.lower() for word in banned):

        state["answer"] = "❌ This request violates the safety guardrails."

        state["steps"].append("Guardrail Triggered")

        return state

    plan = llm.invoke(
        f"Create a short research plan for:\n\n{question}"
    ).content

    state["plan"] = plan
    state["steps"].append("Planner")

    return state


def web_node(state):

    if state["answer"] != "":
        return state

    state["web_results"] = web_search(state["question"])

    state["steps"].append("Web Search")

    return state


def rag_node(state):

    if state["answer"] != "":
        return state

    state["rag_results"] = rag_search(state["question"])

    state["steps"].append("RAG Search")

    return state


def answer_node(state):

    if state["answer"] != "":
        return state

    prompt = f"""
Question:
{state['question']}

Plan:
{state['plan']}

Web:
{state['web_results']}

Documentation:
{state['rag_results']}

Write a concise research answer.
"""

    state["answer"] = llm.invoke(prompt).content

    state["steps"].append("Answer Generation")

    return state