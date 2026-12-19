
import json

from retrieval_metrics import (
    precision_at_k,
    recall_at_k,
    reciprocal_rank
)


def evaluate_retrieval(k=3):

    with open("evaluation_dataset.json", "r", encoding="utf-8") as file:
        dataset = json.load(file)

    with open("qdrant_results.json", "r", encoding="utf-8") as file:
        results = json.load(file)

    results_by_question = {
        item["question"]: item for item in results
    }

    evaluation_report = []

    for item in dataset:
        question = item["question"]
        relevant_ids = item["relevant_chunk_ids"]

        result = results_by_question.get(question)

        if result is None:
            print(f"Missing result: {question}")
            continue

        retrieved_ids = result["retrieved_chunk_ids"]

        precision = precision_at_k(
            retrieved_ids, relevant_ids, k
        )

        recall = recall_at_k(
            retrieved_ids, relevant_ids, k
        )

        mrr = reciprocal_rank(
            retrieved_ids, relevant_ids
        )

        evaluation_report.append({
            "question": question,
            "precision": precision,
            "recall": recall,
            "reciprocal_rank": mrr
        })

    valid_recalls = [
        item["recall"]
        for item in evaluation_report
        if item["recall"] is not None
    ]

    total = len(evaluation_report)

    summary = {
        "total_questions": total,
        "average_precision": (
            sum(item["precision"] for item in evaluation_report) / total
            if total else 0
        ),
        "average_recall": (
            sum(valid_recalls) / len(valid_recalls)
            if valid_recalls else 0
        ),
        "mrr": (
            sum(item["reciprocal_rank"] for item in evaluation_report) / total
            if total else 0
        )
    }

    report = {
        "summary": summary,
        "question_results": evaluation_report
    }

    with open("evaluation_report.json", "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4, ensure_ascii=False)

    print(json.dumps(summary, indent=4))


if __name__ == "__main__":
    evaluate_retrieval(k=3)