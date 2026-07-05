import json
from pathlib import Path
from src.generator import ask

INPUT_FILE = "golden.jsonl"
OUTPUT_FILE = "evaluation_results.json"


results = []

with open(INPUT_FILE, "r", encoding="utf-8") as f:

    for line in f:

        sample = json.loads(line)

        question = sample["question"]
        expected = sample["answer"]

        answer, docs, rewritten, citations = ask(question)

        results.append(
            {
                "question": question,
                "expected_answer": expected,
                "generated_answer": answer,
                "rewritten_query": rewritten,
                "citations": citations,
            }
        )

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(results, f, indent=4)

print("Evaluation completed!")
print(f"Saved results to {OUTPUT_FILE}")