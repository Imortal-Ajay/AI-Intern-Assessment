# Task 1 – Evaluation

## Evaluation Method

The chatbot was evaluated using a manually created golden dataset consisting of 25 questions covering:

* 18 single-document questions
* 5 multi-document reasoning questions
* 2 intentionally unanswerable questions

For every question the system recorded:

* Original Question
* Rewritten Query
* Generated Answer
* Retrieved Citations

The generated answers were compared against the expected answers to verify retrieval quality and correctness.

## Observations

### Strengths

* Correct retrieval for most documentation questions.
* Hybrid retrieval improved recall compared to vector search alone.
* Cross-Encoder reranking consistently improved the relevance of retrieved chunks.
* Query rewriting improved retrieval for vague or incomplete questions.
* Source citations allowed every answer to be traced back to the original documentation.

### Limitations

* Multi-document synthesis questions remain more challenging than single-document lookups.
* Performance depends on chunk size and retrieval quality.
* Some ambiguous questions may retrieve overlapping chunks.

## Future Improvements

* Add Reciprocal Rank Fusion (RRF) instead of simple merging.
* Improve query rewriting using a dedicated rewriting model.
* Add streaming responses.
* Improve citation formatting with section headings.
* Support larger documentation collections.

## Conclusion

The implemented Retrieval-Augmented Generation system successfully retrieves relevant FastAPI documentation, reranks retrieved results, rewrites ambiguous queries, generates grounded answers, and provides citations for every response. The application demonstrates the complete RAG pipeline requested in the assessment.
