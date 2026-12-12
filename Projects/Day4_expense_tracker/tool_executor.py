
import json
from expense_tools import add_expense, get_expenses, calculate_total

AVAILABLE_TOOLS = {
    "add_expense": add_expense,
    "get_expenses": get_expenses,
    "calculate_total": calculate_total
}

def execute_tool(tool_call):
    function_name = tool_call.function.name
    arguments = tool_call.function.arguments

    arguments_dict = json.loads(arguments)

    function_to_call = AVAILABLE_TOOLS.get(function_name)

    if function_to_call is None:
        raise ValueError(f"Unknown tool: {function_name}")

    return function_to_call(**arguments_dict)
