from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

# Load the same embedding model used during ingestion
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

from pathlib import Path
TASK1_DIR = Path(__file__).resolve().parent.parent

# Load the existing Chroma database
vectorstore = Chroma(
    persist_directory=str(TASK1_DIR / "chroma_db"),
    embedding_function=embeddings,
    collection_name="fastapi_docs"
)

# Create retriever
retriever = vectorstore.as_retriever(
    search_kwargs={"k": 3}
)

def retrieve(query):
    return retriever.invoke(query)