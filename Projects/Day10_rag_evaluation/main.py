import json

from rag import generate_answer
from document_processor import load_document, create_chunks
from vector_db import client, initialize_vector_db, store_documents, search_documents
# import qdrant_results.json as qdrant_results

# initialize_vector_db()

# print(client.get_collections())

if __name__ == "__main__":
    # initialize_vector_db()

    # document = load_document("AI_Engineering_15_Day_Practice_Plan.pdf")
    # chunks = create_chunks(document, chunk_size=500, overlap=100)

    # store_documents(chunks, user_id="jaydeep")

    # print(f"Stored {len(chunks)} chunks successfully!")

    with open("evaluation_dataset.json", "r") as f:
        evaluation_results = json.load(f)

    all_results = []

    for result in evaluation_results:
        results = {}

        search_query = result.get("question", "").strip()
        search_results = search_documents(
            search_query,
            user_id="jaydeep",
            limit=3
        )

        results["question"] = search_query

        results["retrieved_chunk_ids"] = [
            item["id"] for item in search_results
        ]

        if not search_results:
            results["answer"] = "I don't know. No relevant information was found."
        else:
            answer = generate_answer(search_query, search_results)
            results["answer"] = answer

        all_results.append(results)

    with open("qdrant_results.json", "w") as f:
        json.dump(all_results, f, indent=4)

    # print("results:", results)
    # print(f"Generated Answer: {answer}")
