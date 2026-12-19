from rag import generate_answer
from document_processor import load_document, create_chunks
from vector_db import client, initialize_vector_db, store_documents, search_documents

# initialize_vector_db()

# print(client.get_collections())

if __name__ == "__main__":
    # initialize_vector_db()

    # document = load_document("AI_Engineering_15_Day_Practice_Plan.pdf")
    # chunks = create_chunks(document, chunk_size=500, overlap=100)

    # store_documents(chunks, user_id="jaydeep")

    # print(f"Stored {len(chunks)} chunks successfully!")

    search_query = "Can you tell on which day we studied about the function calling and tools ?"
    search_results = search_documents(search_query, user_id="jaydeep", limit=3)

    if not search_results:
        print("I don't know. No relevant information was found in the documents.")
        exit()

    answer = generate_answer(search_query, search_results)
    print(f"Generated Answer: {answer}")
