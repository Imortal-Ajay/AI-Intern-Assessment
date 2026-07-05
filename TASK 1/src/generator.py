from langchain_ollama import ChatOllama
from src.hybrid_retriever import hybrid_search
from src.vector_retriever import vector_search

# ----------------------------
# LLM
# ----------------------------

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0,
)

# ----------------------------
# Query Rewriter
# ----------------------------

def rewrite_query(query):

    prompt = f"""
Rewrite the following user question so it is clearer and better suited
for searching FastAPI documentation.

Return ONLY the rewritten query.

Question:
{query}
"""

    response = llm.invoke(prompt)

    return response.content.strip()

# ----------------------------
# Main RAG Function
# ----------------------------

def ask(query, mode="Hybrid + Reranker"):

    rewritten = rewrite_query(query)

    if mode == "Vector Only":
        docs = vector_search(rewritten)
    else:
        docs = hybrid_search(rewritten)

    context = "\n\n".join(
        doc.page_content for doc in docs
    )

    prompt = f"""
You are an expert FastAPI Documentation Assistant.

IMPORTANT RULES:

1. Answer ONLY using the documentation below.
2. Never use your own knowledge.
3. Never guess.
4. If the documentation does not contain the answer, reply EXACTLY:

I couldn't find that information in the documentation.

5. Keep answers concise and accurate.
6. Use only the provided context.

================================================

DOCUMENTATION

{context}

================================================

QUESTION

{rewritten}

================================================

ANSWER
"""

    response = llm.invoke(prompt)

    citations = []

    for doc in docs:
        citations.append(
            doc.metadata.get("source", "Unknown")
        )

    return (
        response.content,
        docs,
        rewritten,
        citations
    )