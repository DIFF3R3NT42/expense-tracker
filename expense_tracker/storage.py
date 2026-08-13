import json
from .expense import Expense


def save_expenses(expenses, filename):
    expense_dicts = []
    for expense in expenses:
        expense_dicts.append(expense.to_dict())
    with open(filename, "w") as f:
        json.dump(expense_dicts, f)



def load_expenses(filename):
    objects_list = []
    with open(filename, 'r') as f:
        data = json.load(f)
    for item in data:
        expense = Expense.from_dict(item)
        objects_list.append(expense)
    return objects_list
