
from config import groq_api_key
from groq import AsyncGroq

groq_client = AsyncGroq(api_key=groq_api_key)

MODEL = "openai/gpt-oss-120b"


async def get_llm_response(messages: list) -> str:
    response = await groq_client.chat.completions.create(
        model=MODEL,
        messages=messages,
        temperature=0,
        max_tokens=1000,
        stream=True
    )

    async for chunk in response:
        content = chunk.choices[0].delta.content

        if content:
            yield content
