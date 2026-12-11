from config import groq_api_key
from groq import Groq

groq_client = Groq(api_key=groq_api_key)
model = "openai/gpt-oss-120b"

def generate(system_prompt, user_prompt) -> str:
    system_prompt = {
            "role": "system",
            "content": system_prompt
    }
    user_prompt = { 
        "role": "user",
        "content": user_prompt
    }
    messages = [system_prompt, user_prompt]
    response = groq_client.chat.completions.create(model=model, messages=messages)
    return response.choices[0].message.content
