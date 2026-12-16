from document_processor import load_document, create_chunks
from vector_db import client, initialize_vector_db, store_documents

# initialize_vector_db()

# print(client.get_collections())

if __name__ == "__main__":
    initialize_vector_db()

    document = load_document("sample.pdf")
    chunks = create_chunks(document, chunk_size=1000, overlap=200)

    store_documents(chunks, user_id="user_001")

    print(f"Stored {len(chunks)} chunks successfully!")