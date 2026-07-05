from pathlib import Path

from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

print("Loading markdown files...")

docs = []

for file in Path("data").rglob("*.md"):
    loader = TextLoader(str(file), encoding="utf-8")
    docs.extend(loader.load())

print(f"Loaded {len(docs)} markdown files")

splitter = RecursiveCharacterTextSplitter(
    chunk_size=800,
    chunk_overlap=150,
)

chunks = splitter.split_documents(docs)

print(f"Created {len(chunks)} chunks")

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vectorstore = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    collection_name="fastapi_docs",
    persist_directory="./chroma_db",
)

print("✅ Vector database created successfully!")