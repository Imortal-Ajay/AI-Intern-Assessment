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

def run_sql(query):

    try:

        result = subprocess.run(
            [
                sys.executable,
                os.path.abspath(
                    os.path.join(BASE_DIR, "..", "TASK 3", "server.py")
                )
            ],
            capture_output=True,
            text=True,
            timeout=10
        )

        return result.stdout if result.stdout else "Query executed."

    except Exception as e:
        return str(e)