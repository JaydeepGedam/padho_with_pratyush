
from config import groq_api_key
from groq import Groq

groq_client = Groq(api_key=groq_api_key)

MODEL = "openai/gpt-oss-120b"


def get_llm_response(
    messages: list,
    tools: list
):
    response = groq_client.chat.completions.create(
        model=MODEL,
        messages=messages,
        tools=tools,
        tool_choice="auto",
        temperature=0
    )

    if not response.choices:
        raise ValueError("LLM returned no choices")

    message = response.choices[0].message

    if not message.content and not message.tool_calls:
        raise ValueError("LLM returned neither content nor tool calls")

    return response
