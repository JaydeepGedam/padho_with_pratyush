import json
from embedding import generate_embeddings
from similarity import cosine_similarity

def load_faqs(file_path: str) -> list[dict]:
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)

def prepare_faq_embeddings(faqs: list[dict]):
    for faq in faqs:
        faq["embedding"] = generate_embeddings(faq["question"])
    return faqs

def search_faq(user_query: str, faq_embeddings: list[dict]):
    if not user_query.strip():
        raise ValueError("Search query cannot be empty")

    if not faq_embeddings:
        raise ValueError("No FAQs available")

    query_embedding = generate_embeddings(user_query)
    similarities = []

    for faq in faq_embeddings:
        similarity_score = cosine_similarity(
            query_embedding,
            faq["embedding"]
        )
        print(f"faq: {faq}")
        similarities.append((faq, similarity_score))

    similarities.sort(key=lambda item: item[1], reverse=True)

    return similarities