from typing import TypedDict, List


class AgentState(TypedDict):
    question: str
    plan: str
    web_results: str
    rag_results: str
    answer: str
    steps: List[str]