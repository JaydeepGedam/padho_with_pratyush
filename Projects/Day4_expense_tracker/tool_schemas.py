ADD_EXPENSE_TOOL = {
    "type": "function",
    "function": {
        "name": "add_expense",
        "description": (
            "Record a new expense when the user explicitly asks to add or "
            "record an expense. Extract the amount in INR, expense category, "
            "and a short description from the user's message."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "amount": {
                    "type": "number",
                    "description": "Expense amount in Indian Rupees. Must be greater than zero."
                },
                "category": {
                    "type": "string",
                    "description": "Category to which the expense belongs, such as Food, Travel, Rent, or Shopping."
                },
                "description": {
                    "type": "string",
                    "description": "Short description explaining what the expense was for."
                }
            },
            "required": ["amount", "category", "description"]
        }
    }
}

GET_EXPENSES_TOOL = {
    "type": "function",
    "function": {
        "name": "get_expenses",
        "description": "Retrieve all expenses recorded by the user.",
        "parameters": {
            "type": "object",
            "properties": {},
            "required": []
        }
    }
}


CALCULATE_TOTAL_TOOL = {
    "type": "function",
    "function": {
        "name": "calculate_total",
        "description": "Calculate the total amount of all recorded expenses in INR.",
        "parameters": {
            "type": "object",
            "properties": {},
            "required": []
        }
    }
}