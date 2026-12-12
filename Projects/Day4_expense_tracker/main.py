
import json

from llm_client import get_llm_response
from prompts import SYSTEM_PROMPT
from tool_schemas import (
    ADD_EXPENSE_TOOL,
    GET_EXPENSES_TOOL,
    CALCULATE_TOTAL_TOOL
)
from tool_executor import execute_tool

tools = [
    ADD_EXPENSE_TOOL,
    GET_EXPENSES_TOOL,
    CALCULATE_TOTAL_TOOL
]

messages = [
    {"role": "system", "content": SYSTEM_PROMPT}
]

while True:

    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        print("Goodbye!")
        break

    messages.append({
        "role": "user",
        "content": user_input
    })

    while True:

        response = get_llm_response(
            messages=messages,
            tools=tools
        )

        # print(response)

        assistant_message = response.choices[0].message

        # No more tool calls: display final response
        if not assistant_message.tool_calls:
            # print("messages inside: ", messages)
            print("\nAssistant:", assistant_message.content)

            messages.append({
                "role": "assistant",
                "content": assistant_message.content
            })
            break

        # print(assistant_message)
        # Store assistant tool call request
        messages.append(
            assistant_message.model_dump(exclude_none=True)
        )

        # print(messages)
        # Execute all requested tools
        for tool_call in assistant_message.tool_calls:

            result = execute_tool(tool_call)

            print(f"\nTool executed: {tool_call.function.name}")

            # Send tool result back to LLM
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": json.dumps(result)
            })
            # print(messages)
