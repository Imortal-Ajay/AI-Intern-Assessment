from typing import TypedDict, List


class AgentState(TypedDict):
    question: str
    retrieved_docs: List[str]
    plan: str
    mcp_result: str
    answer: str
    activity: List[str]
    latency: float