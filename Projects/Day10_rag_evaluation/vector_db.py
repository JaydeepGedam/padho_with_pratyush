
from qdrant_client import QdrantClient, models
from config import qdrant_api_key, qdrant_url
from uuid import uuid4
from embedding import generate_embeddings

import json
COLLECTION_NAME = "knowledge_base"
VECTOR_SIZE = 384

client = QdrantClient(url=qdrant_url, api_key=qdrant_api_key, timeout=60)

# all_points, next_offset = client.scroll(
#     collection_name=COLLECTION_NAME,
#     scroll_filter=models.Filter(
#         must=[
#             models.FieldCondition(
#                 key="user_id",
#                 match=models.MatchValue(value="jaydeep")
#             )
#         ]
#     ),
#     limit=100,
#     with_payload=True,
#     with_vectors=False
# )

# chunks = []

# for point in all_points:
#     chunks.append({
#         "uuid": str(point.id),
#         "chunk_index": point.payload.get("chunk_index"),
#         "text": point.payload.get("text"),
#         "page_number": point.payload.get("page_number")
#     })

# with open("qdrant_chunks.json", "w") as f:
#     json.dump(chunks, f, indent=4)

# print(f"Exported {len(chunks)} chunks")

def initialize_vector_db():
    # Create collection if it doesn't exist
    if not client.collection_exists(collection_name=COLLECTION_NAME):
        client.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=models.VectorParams(
                size=VECTOR_SIZE,
                distance=models.Distance.COSINE
            ),
        )

    print(f"Collection '{COLLECTION_NAME}' is ready.")

    # Create payload index for user_id
    client.create_payload_index(
        collection_name=COLLECTION_NAME,
        field_name="user_id",
        field_schema=models.PayloadSchemaType.KEYWORD
    )

    print("Payload index for user_id is ready.")


def store_documents(chunks: list[dict], user_id: str):
    if not chunks:
        raise ValueError("Chunks list is empty.")

    points = []

    for chunk in chunks:
        text = chunk.get("text", "")
        metadata = chunk.get("metadata", {})
        embedding = generate_embeddings(text)

        point = models.PointStruct(
            id=str(uuid4()),
            vector=embedding,
            payload={
                "text": chunk["text"],
                **chunk["metadata"],
                "user_id": user_id
            }
        )

        points.append(point)

    client.upsert(
        collection_name=COLLECTION_NAME,
        points=points
    )


def search_documents(query: str, user_id: str, limit: int = 5):
    if not query.strip():
        raise ValueError("Query cannot be empty")

    embedding = generate_embeddings(query)

    filter_condition = models.Filter(
        must=[
            models.FieldCondition(
                key="user_id",
                match=models.MatchValue(value=user_id)
            )
        ]
    )

    points = client.query_points(
        collection_name=COLLECTION_NAME,
        query=embedding,
        limit=limit,
        query_filter=filter_condition
    ).points

    # print("points:", points)

    return [
        {
            "id": point.id,
            "score": point.score,
            "payload": point.payload
        }
        for point in points
    ]