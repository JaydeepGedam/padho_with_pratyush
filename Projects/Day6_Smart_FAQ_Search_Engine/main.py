from search import load_faqs, prepare_faq_embeddings, search_faq

# Step 1: Load FAQs from JSON
faqs = load_faqs("faq_data.json")

# Step 2: Generate embeddings for all FAQs
faq_embeddings = prepare_faq_embeddings(faqs)

# Step 3: Accept user query
user_query = "How can I reset my password?"

# Step 4: Search for matching FAQ
results = search_faq(user_query, faq_embeddings)

# Step 5: Display results
for faq, score in results:
    print(f"Question: {faq['question']}")
    print(f"Answer: {faq['answer']}")
    print(f"Similarity: {score:.4f}")
    print("-" * 40)