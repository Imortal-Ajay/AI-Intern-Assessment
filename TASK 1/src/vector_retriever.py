from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

from pathlib import Path
TASK1_DIR = Path(__file__).resolve().parent.parent

vectorstore = Chroma(
    persist_directory=str(TASK1_DIR / "chroma_db"),
    embedding_function=embeddings,
    collection_name="fastapi_docs",
)

def vector_search(query, k=5):
    return vectorstore.similarity_search(query, k=k)