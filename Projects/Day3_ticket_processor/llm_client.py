from config import groq_api_key
from groq import Groq

groq_client = Groq(api_key=groq_api_key)
model = "openai/gpt-oss-120b"

response_format={"type": "json_object"}

def generate(system_prompt, user_prompt, temperature, max_tokens) -> str:
    system_prompt = {
            "role": "system",
            "content": system_prompt
    }
    user_prompt = { 
        "role": "user",
        "content": user_prompt
    }
    messages = [system_prompt, user_prompt]
    response = groq_client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=temperature,
        max_tokens=max_tokens,
        response_format=response_format)
    
    if not response.choices:
        raise ValueError("LLM returned no choices")

    content = response.choices[0].message.content

    if content is None or not content.strip():
        raise ValueError("LLM returned empty content")

    return content
