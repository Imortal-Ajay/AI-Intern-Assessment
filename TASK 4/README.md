# 🚀 Developer Support Assistant (Integrated Capstone)

## Overview

This project is the final capstone integrating all previous tasks into a single AI-powered developer assistant.

The application combines:

- **Task 1:** Hybrid Retrieval-Augmented Generation (Hybrid RAG)
- **Task 2:** LangGraph-based Agent
- **Task 3:** MCP Database Server
- **Task 4:** Unified Streamlit Interface

The assistant answers developer questions, retrieves documentation, reasons about the problem, executes database operations when necessary, and provides citations along with system activity.

---

# Features

## Hybrid RAG

- Vector Search (Chroma)
- BM25 Lexical Retrieval
- Hybrid Retrieval
- Local Llama 3.2 Generation

---

## LangGraph Agent

- Planner Node
- Retrieval Node
- Database Tool Node
- Answer Generation Node

---

## MCP Integration

- SQLite Database
- Read-only Query Execution
- Tool Validation
- Diagnostic Query Support

---

## Streamlit Dashboard

- Chat Interface
- Live Activity Panel
- Retrieved Documentation
- Database Results
- Latency Counter
- Estimated Cost
- Action Button

---

# Architecture

```
User

↓

Streamlit UI

↓

LangGraph Agent

↓

Hybrid RAG

↓

MCP Database

↓

Final Answer
```

---

# Folder Structure

```
TASK 4

app.py

graph.py

nodes.py

tools.py

state.py

README.md

LIMITATIONS.md

architecture.md
```

---

# Installation

Install dependencies

```bash
pip install -r requirements.txt
```

---

# Run

```bash
streamlit run app.py
```

---

# Components Used

## Task 1

Hybrid Retrieval System

- Chroma Vector Search
- BM25 Search
- Llama 3.2

---

## Task 2

LangGraph Workflow

Planner

↓

Retriever

↓

Database Tool

↓

Answer

---

## Task 3

FastMCP Server

Database Explorer

SQLite

Read-only SQL

---

# Sample Prompts

What is FastAPI?

Explain dependency injection.

How do path parameters work?

Show all employees.

Count employees.

---

# Technologies

- Python
- Streamlit
- LangGraph
- LangChain
- ChromaDB
- SQLite
- FastMCP
- Ollama
- HuggingFace Embeddings

---

# Future Improvements

- Authentication
- Persistent Memory
- Cloud Deployment
- Production LLM
- Better Cost Tracking