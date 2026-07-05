from graph import app

result = app.invoke(
    {
        "question": "What is FastAPI?",
        "plan": "",
        "web_results": "",
        "rag_results": "",
        "answer": "",
        "steps": [],
    }
)

print(result["answer"])

print()

print(result["steps"])