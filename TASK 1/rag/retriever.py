import chromadb
from sentence_transformers import SentenceTransformer

from rag.config import *

client = chromadb.PersistentClient(
    path=CHROMA_DB_PATH
)

collection = client.get_collection(
    COLLECTION_NAME
)

embedding_model = SentenceTransformer(
    EMBEDDING_MODEL
)


def retrieve(question):

    embedding = embedding_model.encode(
        question
    ).tolist()

    results = collection.query(
        query_embeddings=[embedding],
        n_results=TOP_K
    )

    return results