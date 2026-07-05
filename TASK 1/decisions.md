# Task 1 – Design Decisions

## Chunking Strategy

I used a Recursive Character Text Splitter with a chunk size of **800 characters** and an overlap of **150 characters**.

This approach preserves enough surrounding context while ensuring that individual chunks remain small enough for efficient embedding and retrieval.

## Embedding Model

The project uses **sentence-transformers/all-MiniLM-L6-v2** through HuggingFace.

Reasons for choosing this model:

* Fast embedding generation
* Good semantic search performance
* Lightweight enough to run locally
* Widely used in Retrieval-Augmented Generation systems

## Vector Database

I selected **ChromaDB** because it:

* Runs locally without external services
* Integrates well with LangChain
* Supports efficient similarity search
* Is easy to persist and reload

## Hybrid Retrieval

The retrieval system combines:

* Semantic Vector Search (ChromaDB)
* BM25 Keyword Search

The results from both retrieval methods are merged before reranking.

This improves recall for both semantic and keyword-based queries.

## Reranker

A Cross Encoder model (**cross-encoder/ms-marco-MiniLM-L-6-v2**) reranks the retrieved documents.

Unlike embedding similarity, the reranker evaluates the complete query-document pair, improving relevance before passing the context to the language model.

## Query Rewriting

Before retrieval, the user's question is rewritten using the language model.

This makes vague or incomplete questions more specific, improving retrieval quality.

## Language Model

The application uses **Llama 3.2 3B** running locally through Ollama.

Running locally avoids API costs and keeps the entire application offline.

## Hallucination Prevention

The assistant is instructed to answer **only** from the retrieved documentation.

If sufficient evidence is unavailable, it responds with:

> "I couldn't find that information in the documentation."

instead of generating unsupported answers.
