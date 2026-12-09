
from typing import TypedDict
from langgraph.graph import StateGraph, END


# 1. Define State
class CalculatorState(TypedDict):
    number1: int
    number2: int
    operation: str
    result: int | float


# 2. Define operation nodes
def addition_node(state: CalculatorState) -> dict:
    return {
        "result": state["number1"] + state["number2"]
    }


def subtraction_node(state: CalculatorState) -> dict:
    return {
        "result": state["number1"] - state["number2"]
    }


def multiplication_node(state: CalculatorState) -> dict:
    return {
        "result": state["number1"] * state["number2"]
    }


def division_node(state: CalculatorState) -> dict:
    if state["number2"] == 0:
        raise ValueError("Cannot divide by zero")

    return {
        "result": state["number1"] / state["number2"]
    }


# 3. Define routing function
def route_operation(state: CalculatorState) -> str:
    operation = state["operation"]

    if operation == "add":
        return "addition"

    elif operation == "subtract":
        return "subtraction"

    elif operation == "multiply":
        return "multiplication"

    elif operation == "divide":
        return "division"

    else:
        raise ValueError("Invalid operation")


# 4. Initialize graph
builder = StateGraph(CalculatorState)


# 5. Register nodes
builder.add_node("router_node", lambda state: {})

builder.add_node("addition_node", addition_node)
builder.add_node("subtraction_node", subtraction_node)
builder.add_node("multiplication_node", multiplication_node)
builder.add_node("division_node", division_node)


# 6. Set entry point
builder.set_entry_point("router_node")


# 7. Define conditional routing
builder.add_conditional_edges(
    "router_node",
    route_operation,
    {
        "addition": "addition_node",
        "subtraction": "subtraction_node",
        "multiplication": "multiplication_node",
        "division": "division_node"
    }
)


# 8. Connect operation nodes to END
builder.add_edge("addition_node", END)
builder.add_edge("subtraction_node", END)
builder.add_edge("multiplication_node", END)
builder.add_edge("division_node", END)


# 9. Compile graph
calculator_graph = builder.compile()


# 10. Execute graph
if __name__ == "__main__":

    result = calculator_graph.invoke({
        "number1": 10,
        "number2": 20,
        "operation": "divide"
    })

    print(result)