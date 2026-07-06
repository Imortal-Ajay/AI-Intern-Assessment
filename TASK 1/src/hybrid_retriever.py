from pathlib import Path

from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from rank_bm25 import BM25Okapi
from sentence_transformers import CrossEncoder

# =====================================================
# Embedding Model
# =====================================================

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# =====================================================
# Chroma Vector Store
# =====================================================

# Resolve absolute paths relative to this file's location
TASK1_DIR = Path(__file__).resolve().parent.parent

vectorstore = Chroma(
    persist_directory=str(TASK1_DIR / "chroma_db"),
    embedding_function=embeddings,
    collection_name="fastapi_docs",
)

# =====================================================
# Load Markdown Documents
# =====================================================

docs = []

for file in (TASK1_DIR / "data").rglob("*.md"):
    try:
        loader = TextLoader(
            str(file),
            encoding="utf-8",
            autodetect_encoding=True,
        )
        docs.extend(loader.load())
    except Exception as e:
        print(f"Skipping {file}: {e}")

print(f"Loaded {len(docs)} documents")

# =====================================================
# Chunk Documents
# =====================================================

splitter = RecursiveCharacterTextSplitter(
    chunk_size=800,
    chunk_overlap=150,
)

chunks = splitter.split_documents(docs)

print(f"Created {len(chunks)} chunks")

# =====================================================
# BM25 Index
# =====================================================

texts = [doc.page_content for doc in chunks]
tokenized = [text.lower().split() for text in texts]

bm25 = BM25Okapi(tokenized)

# =====================================================
# Cross Encoder Reranker
# =====================================================

print("Loading Cross Encoder...")

reranker = CrossEncoder(
    "cross-encoder/ms-marco-MiniLM-L-6-v2"
)

print("Cross Encoder Ready!")

# =====================================================
# Hybrid Retrieval
# =====================================================

def hybrid_search(query, k=5):

    # ---------- Vector Search ----------
    vector_results = vectorstore.similarity_search(
        query,
        k=10,
    )

    # ---------- BM25 ----------
    bm25_scores = bm25.get_scores(
        query.lower().split()
    )

    ranked = sorted(
        zip(bm25_scores, chunks),
        key=lambda x: x[0],
        reverse=True,
    )

    bm25_results = [
        doc
        for _, doc in ranked[:10]
    ]

    # ---------- Merge ----------
    merged = []
    seen = set()

    for doc in vector_results + bm25_results:

        if doc.page_content not in seen:

            seen.add(doc.page_content)
            merged.append(doc)

    # ---------- Cross Encoder ----------
    pairs = [
        [query, doc.page_content]
        for doc in merged
    ]

    scores = reranker.predict(pairs)

    reranked = sorted(
        zip(scores, merged),
        key=lambda x: x[0],
        reverse=True,
    )

    final_docs = [
        doc
        for _, doc in reranked[:k]
    ]

    return final_docs