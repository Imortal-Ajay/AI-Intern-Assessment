import os
import sys
import subprocess

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TASK1_PATH = os.path.abspath(os.path.join(BASE_DIR, "..", "TASK 1"))

if TASK1_PATH not in sys.path:
    sys.path.insert(0, TASK1_PATH)

try:
    import src.generator as generator

    print("=" * 60)
    print("GENERATOR MODULE:", generator.__file__)
    print("=" * 60)

    ask = generator.ask

except Exception as e:
    print("=" * 60)
    print("IMPORT ERROR")
    print(type(e).__name__)
    print(e)
    print("=" * 60)
    ask = None


def rag_tool(question):

    if ask is None:
        return "Task 1 unavailable.", []

    try:
        answer, docs, _, citations = ask(question)

        return answer, docs

    except Exception as e:
        return f"Task 1 Runtime Error:\n{e}", []


# =====================================================
# TASK 3
# =====================================================

TASK3_PATH = os.path.abspath(os.path.join(BASE_DIR, "..", "task 3"))

def run_sql(query):

    try:
        if TASK3_PATH not in sys.path:
            sys.path.insert(0, TASK3_PATH)

        import server
        res = server.run_query(query)
        if isinstance(res, dict) and "error" in res:
            return f"Database Error: {res['error']}"
        
        # Format the rows nicely
        if isinstance(res, list):
            if len(res) == 0:
                return "No rows returned."
            return "\n".join(str(row) for row in res)
        return str(res)

    except Exception as e:
        return str(e)