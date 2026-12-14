import numpy as np

def cosine_similarity(vector_a, vector_b):
    vector_a = np.asarray(vector_a)
    vector_b = np.asarray(vector_b)

    # Why(asarray()) is useful?

    # AI models generate embeddings as numerical vectors. Converting them into NumPy arrays makes mathematical operations like dot products, normalization, and similarity calculations easier.

    if vector_a.shape != vector_b.shape:
        raise ValueError("Vectors must have the same dimensions")

    denominator = np.linalg.norm(vector_a) * np.linalg.norm(vector_b)

    if denominator == 0:
        raise ValueError("Cannot calculate similarity for a zero vector")

    return float(np.dot(vector_a, vector_b) / denominator)

# a = np.array([1, 0, 1])
# b = np.array([1, 0, 1])
# c = np.array([0, 1, 0])

# print(cosine_similarity(a, b))
# print(cosine_similarity(a, c))

# Operation	Purpose
# np.dot(A, B)	Calculates the dot product
# np.linalg.norm(A)	Calculates the magnitude (length) of vector A
# np.linalg.norm(B)	Calculates the magnitude (length) of vector B
# Division	Normalizes the dot product