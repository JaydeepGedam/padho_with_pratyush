
def precision_at_k(retrieved_ids, relevant_ids, k=3):
    retrieved = retrieved_ids[:k]

    if not retrieved:
        return 0.0

    relevant_count = sum(
        1 for chunk_id in retrieved
        if chunk_id in relevant_ids
    )

    return relevant_count / len(retrieved)


def recall_at_k(retrieved_ids, relevant_ids, k=3):
    if not relevant_ids:
        return None

    retrieved = retrieved_ids[:k]

    relevant_count = len(
        set(retrieved) & set(relevant_ids)
    )

    return relevant_count / len(set(relevant_ids))


def reciprocal_rank(retrieved_ids, relevant_ids):
    relevant_ids = set(relevant_ids)

    for rank, chunk_id in enumerate(retrieved_ids, start=1):
        if chunk_id in relevant_ids:
            return 1 / rank

    return 0.0