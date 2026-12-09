import ast
import json
import operator
import os
from pathlib import Path

from dotenv import load_dotenv
from groq import Groq
from tavily import TavilyClient

# Load .env from the project root (padho_with_pratyush/.env)
# ENV_PATH = Path(__file__).resolve().parents[2] / ".env"
# load_dotenv(ENV_PATH)

load_dotenv()
groq_api_key=os.getenv("groq_api_key")
tavily_api_key=os.getenv("tavily_api_key")

GROQ_MODEL = "openai/gpt-oss-120b"

groq_client=Groq(api_key=groq_api_key)
tavily_client=TavilyClient(api_key=tavily_api_key)


# ---------------- Tool implementations ----------------

def web_search(query: str) -> str:
    """Search the web with Tavily and return the results as text."""
    response = tavily_client.search(query=query, max_results=3)
    results = response.get("results", [])
    if not results:
        return "No results found."
    return "\n\n".join(
        f"Title: {r.get('title')}\nURL: {r.get('url')}\nContent: {r.get('content')}"
        for r in results
    )


_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
    ast.FloorDiv: operator.floordiv,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}


def _eval_node(node):
    if isinstance(node, ast.Expression):
        return _eval_node(node.body)
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in _OPERATORS:
        return _OPERATORS[type(node.op)](_eval_node(node.left), _eval_node(node.right))
    if isinstance(node, ast.UnaryOp) and type(node.op) in _OPERATORS:
        return _OPERATORS[type(node.op)](_eval_node(node.operand))
    raise ValueError("Unsupported expression")


def calculator(expression: str) -> str:
    """Safely evaluate an arithmetic expression (no arbitrary code execution)."""
    try:
        tree = ast.parse(expression, mode="eval")
        return str(_eval_node(tree))
    except Exception as e:
        return f"Error: {e}"


# ---------------- Tool definitions (standard OpenAI-style format) ----------------

tools = [
    {
        "type": "function",
        "function": {
            "name": "web_search",
            "description": "Search the web for up-to-date information and return the top results.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "The search query to look up on the web.",
                    }
                },
                "required": ["query"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "calculator",
            "description": "Evaluate a math expression such as '(12 + 8) * 3 / 2' and return the result.",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "The arithmetic expression to evaluate.",
                    }
                },
                "required": ["expression"],
            },
        },
    },
]

available_functions = {
    "web_search": web_search,
    "calculator": calculator,
}


# ---------------- Agent loop ----------------

def run_agent(user_query: str) -> str:
    messages = [
        {
            "role": "system",
            "content": "You are a helpful assistant. Use the web_search tool for current "
                       "information and the calculator tool for math.",
        },
        {"role": "user", "content": user_query},
    ]

    while True:
        response = groq_client.chat.completions.create(
            model=GROQ_MODEL,
            messages=messages,
            tools=tools,
            tool_choice="auto",
        )
        message = response.choices[0].message

        if not message.tool_calls:
            return message.content

        messages.append(message)
        for tool_call in message.tool_calls:
            func = available_functions[tool_call.function.name]
            args = json.loads(tool_call.function.arguments)
            result = func(**args)
            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "name": tool_call.function.name,
                    "content": result,
                }
            )


if __name__ == "__main__":
    while True:
        question = input("\nAsk me something (or 'exit'): ").strip()
        if question.lower() in ("exit", "quit"):
            break
        if question:
            print("\nAgent:", run_agent(question))
