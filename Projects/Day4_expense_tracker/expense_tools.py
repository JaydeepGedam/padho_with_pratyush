from datetime import date

expenses = []

def add_expense(
    amount: float,
    category: str,
    description: str
) -> dict :
    if amount <= 0:
        raise ValueError("Amount cant be less than or equals to zero")
    if not category or not category.strip():
        raise ValueError("Category cannot be empty")

    if not description or not description.strip():
        raise ValueError("Description cannot be empty")

    expense_id = len(expenses)+1
    logged_date = date.today().isoformat()

    expense = {
        "id": expense_id,
        "amount": amount,
        "category": category.strip().title(),
        "description": description.strip(),
        "date": logged_date
    }

    expenses.append(expense)
    return expense

def get_expenses():
    return expenses


def calculate_total():
    return sum(expense["amount"] for expense in expenses)


def get_highest_category():
    pass