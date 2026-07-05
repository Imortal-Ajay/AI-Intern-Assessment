# Task 2 – Design Decisions

## Overview

This project implements an AI-powered Research Assistant using LangGraph, Ollama, and Streamlit. The objective was to build an agent capable of planning research, retrieving information, and generating structured responses while remaining lightweight and fully local.

---

## Why LangGraph?

LangGraph was chosen because it provides a graph-based execution model for LLM applications. Instead of a simple sequential pipeline, the workflow is represented as connected nodes, making it easier to extend, debug, and control execution.

The implementation uses four primary nodes:

* Planner
* Web Search
* Documentation (RAG) Search
* Answer Generation

This modular structure makes it straightforward to add additional tools or reasoning steps in the future.

---

## Why Ollama?

Ollama was selected as the language model backend because it runs completely on the local machine.

Benefits include:

* No external API costs
* No dependency on cloud services
* Improved privacy
* Faster experimentation during development

The project uses the `llama3.2:3b` model for inference.

---

## Search Strategy

The assistant combines two information sources:

1. **Web Search**

   * Uses DuckDuckGo (`ddgs`) to retrieve recent public information.

2. **Documentation Search**

   * Represents the local documentation retrieval component.
   * This design allows future integration with a Retrieval-Augmented Generation (RAG) pipeline without changing the graph structure.

Separating these tools keeps the architecture modular and reusable.

---

## Conditional Routing

Instead of executing every tool for every query, the graph first analyzes the user's question.

Documentation-related questions are routed toward the documentation retrieval path, while broader questions are directed to web search. This reduces unnecessary tool usage and improves response relevance.

---

## Guardrails

A lightweight keyword-based guardrail is implemented before retrieval begins.

Potentially unsafe requests (for example, requests related to malware or illegal activities) are blocked immediately, preventing unnecessary execution of later nodes.

This demonstrates basic safety handling while keeping the implementation simple.

---

## Streamlit Interface

Streamlit was selected because it enables rapid development of interactive AI applications.

The interface provides:

* Question input
* Generated research response
* Execution steps
* Clear visualization of the LangGraph workflow

---

## Future Improvements

Given additional time, the following enhancements would be implemented:

* Full integration with the Task 1 hybrid RAG system
* Semantic query routing instead of keyword routing
* LangSmith or Langfuse tracing for observability
* Conversation memory
* Source citations with confidence scores
* Advanced safety guardrails using LLM-based moderation

---

## Summary

The final system demonstrates a modular LangGraph-based research assistant with planning, tool usage, conditional execution, safety checks, and a simple user interface. The design emphasizes extensibility, local execution, and maintainability while meeting the core objectives of the task.
