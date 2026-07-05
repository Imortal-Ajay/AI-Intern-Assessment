import chromadb
from sentence_transformers import SentenceTransformer

client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_collection("fastapi_docs")

model = SentenceTransformer("all-MiniLM-L6-v2")

while True:

    question = input("\nAsk a question: ")

    embedding = model.encode(question).tolist()

    results = collection.query(
        query_embeddings=[embedding],
        n_results=3
    )

    print("\nTOP MATCHES\n")

    for i, doc in enumerate(results["documents"][0]):

        print("=" * 80)
        print(f"Result {i+1}")
        print("=" * 80)

        print(doc[:700])