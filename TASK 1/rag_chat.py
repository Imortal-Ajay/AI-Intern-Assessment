import os
import chromadb
from sentence_transformers import SentenceTransformer
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()

anthropic_client = Anthropic(
    api_key=os.getenv("ANTHROPIC_API_KEY")
)

from pathlib import Path
TASK1_DIR = Path(__file__).resolve().parent
db = chromadb.PersistentClient(path=str(TASK1_DIR / "chroma_db"))

collection = db.get_collection("fastapi_docs")

embedding_model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

while True:

    question = input("\nAsk a question: ")

    query_embedding = embedding_model.encode(
        question
    ).tolist()

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=3
    )

    retrieved_chunks = results["documents"][0]

    context = "\n\n".join(retrieved_chunks)

    prompt = f"""
You are a FastAPI documentation assistant.

Use ONLY the provided documentation context.

If the answer is not available in the context,
respond with:

I could not find this information in the documentation.

Documentation Context:

{context}

Question:

{question}
"""

    response = anthropic_client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=500,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    print("\n" + "="*80)
    print("ANSWER")
    print("="*80)

    print(response.content[0].text)