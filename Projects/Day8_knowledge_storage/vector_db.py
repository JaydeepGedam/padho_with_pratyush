from qdrant_client import QdrantClient, models
from config import qdrant_api_key, qdrant_url
from uuid import uuid4
from embedding import generate_embeddings

COLLECTION_NAME = "knowledge_base"
VECTOR_SIZE = 384

client = QdrantClient(url=qdrant_url, api_key=qdrant_api_key)

def initialize_vector_db():
    if not client.collection_exists(collection_name=COLLECTION_NAME):
        client.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=models.VectorParams(size=VECTOR_SIZE, distance=models.Distance.COSINE),
        )
    print(f"Collection '{COLLECTION_NAME}' is ready.")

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
                "user_id": user_id,
                "text": text,
                **metadata
            }
        )
        points.append(point)

    client.upsert(
        collection_name=COLLECTION_NAME,
        points=points
    )