from config import groq_api_key
from groq import Groq

groq_client = Groq(api_key=groq_api_key)

MODEL = "openai/gpt-oss-120b"

def generate_answer(query: str, search_results: list[dict]) -> str:
    system_prompt = (
            """
                You are an AI assistant that answers questions using only the provided context.

                Rules:
                1. Answer strictly using the provided context.
                2. Do not use external knowledge or make assumptions.
                3. If the answer is unavailable, say:
                "I don't know. The provided documents do not contain this information."
                4. Keep answers clear and concise.
            """
    )

    context = "\n\n".join(
        f"""Context {i + 1}:
        Content: {result['payload'].get('text', '')}"""
            for i, result in enumerate(search_results)
    )

    response = groq_client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"Question: {query}\n\nContext:\n{context}"}
        ],
        temperature=0
    )

    if not response.choices or not response.choices[0].message.content:
        raise ValueError("LLM returned an empty response.")

    return response.choices[0].message.content.strip()