# FastAPI Documentation RAG Chatbot

## Overview

This project is a Retrieval-Augmented Generation (RAG) chatbot built on the FastAPI documentation corpus. It allows users to ask natural language questions about FastAPI and receive grounded answers with citations from the official documentation.

The application combines semantic search, keyword search, reranking, and query rewriting to improve retrieval quality before generating answers.

---

## Features

* FastAPI documentation ingestion
* Recursive text chunking
* HuggingFace MiniLM embeddings
* Chroma vector database
* Hybrid Retrieval

  * Semantic Vector Search
  * BM25 Keyword Search
* Cross-Encoder Reranking
* Query Rewriting
* Local Llama 3.2 inference using Ollama
* Streamlit chat interface
* Source citations
* Retrieval mode comparison
* Evaluation pipeline
* Golden evaluation dataset

---

## Tech Stack

* Python
* LangChain
* ChromaDB
* HuggingFace
* Ollama
* Llama 3.2
* BM25
* Sentence Transformers
* Streamlit

---

## Project Structure

```text
TASK 1/
│
├── app.py
├── ingest.py
├── evaluate.py
├── decisions.md
├── evaluation.md
├── golden.jsonl
├── requirements.txt
│
├── chroma_db/
├── data/
│
└── src/
    ├── generator.py
    ├── retriever.py
    ├── hybrid_retriever.py
    ├── vector_retriever.py
```

---

## Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the ingestion pipeline:

```bash
python ingest.py
```

Start the chatbot:

```bash
streamlit run app.py
```

---

## Retrieval Pipeline

1. User submits a question.
2. The question is rewritten for better retrieval.
3. Hybrid retrieval combines:

   * Chroma vector search
   * BM25 keyword search
4. A Cross-Encoder reranks the retrieved chunks.
5. The top chunks are passed to the Llama 3.2 model.
6. The model generates a grounded answer with citations.

---

## Evaluation

The project includes:

* Golden dataset (`golden.jsonl`)
* Evaluation script (`evaluate.py`)
* Evaluation report (`evaluation.md`)

---

## Future Improvements

* Reciprocal Rank Fusion (RRF)
* Streaming responses
* Better citation formatting
* Larger documentation collections
* Full automated RAGAS evaluation

---

## Author

Ajay Gopalakrishnan
