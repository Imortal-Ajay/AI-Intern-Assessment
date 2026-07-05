from ddgs import DDGS


# ----------------------------
# Web Search Tool
# ----------------------------

def web_search(query: str) -> str:

    results = []

    with DDGS() as ddgs:

        for r in ddgs.text(query, max_results=3):

            results.append(
                f"""
Title: {r['title']}

Snippet:
{r['body']}

URL:
{r['href']}
"""
            )

    return "\n".join(results)


# ----------------------------
# Local Documentation Tool
# ----------------------------

def rag_search(query: str) -> str:

    return f"""
Task 1 Documentation Search

Query:
{query}

Relevant documentation would normally be retrieved from the
Task 1 RAG pipeline.

(This placeholder is used to keep Task 2 independent.)
"""