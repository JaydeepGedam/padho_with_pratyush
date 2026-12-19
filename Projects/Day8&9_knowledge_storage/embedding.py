from sentence_transformers import SentenceTransformer

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

def generate_embeddings(text: str) -> list[float]:
    if not isinstance(text, str) or not text.strip():
        raise ValueError("Text cannot be empty")

    return model.encode(text).tolist()

# question = "How can I reset my password?"

# embedding = generate_embeddings(question)

# print(embedding)
# print("Vector dimensions:", len(embedding))
    