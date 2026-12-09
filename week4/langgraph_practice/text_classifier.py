from typing import TypedDict
from langgraph.graph import END, StateGraph
import json

#creating state
class State(TypedDict):
    text: str
    category: str

import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key=os.getenv("groq_api_key")

if not my_api_key:
    raise ValueError("Key kaha hai bhai/behen")

client=Groq(api_key=my_api_key)

model = "openai/gpt-oss-120b"

#creating nodes
def classify(state : State) -> dict:
    text = state["text"]
    system_prompt = {
        "role": "system",
        "content": """You are a sentiment classification assistant. Classify the user's input into exactly one category:
                    - Positive
                    - Negative
                    - Neutral

                    Return only a valid JSON response:

                    {
                    "category": "Positive"
                    }

                    Do not include explanations or additional text."""
    }

    user_prompt = {
        "role": "user",
        "content" : text
    }

    messages = [system_prompt, user_prompt]
    response = client.chat.completions.create(model=model, messages=messages, temperature=0)
    result = json.loads(response.choices[0].message.content)
    category = result["category"]

    if category not in ["Positive", "Negative", "Neutral"]:
        raise ValueError("Invalid category returned by LLM")

    return {"category": category}

#initialize graph
builder = StateGraph(State)
builder.add_node("classify", classify)

#Set entrypoint
builder.set_entry_point("classify")

#End Edge
builder.add_edge("classify", END)

#creating graph
graph = builder.compile()

#run
user_text = "Today is Monday."
if __name__ == "__main__":
    result = graph.invoke({"text":user_text})
    print(result)

# print(classify("I absolutely love this new phone!"))

