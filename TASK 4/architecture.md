# Architecture

```mermaid
flowchart TD

A[User]

B[Streamlit UI]

C[LangGraph Agent]

D[Task 1 Hybrid RAG]

E[Task 2 Planner]

F[Task 3 Database]

G[Final Answer]

A --> B

B --> C

C --> D

C --> E

C --> F

D --> G

E --> G

F --> G

G --> B
```