from .expense import Expense
from .storage import save_expenses, load_expenses


class ExpenseTracker:
    def __init__(self):
        self.expenses = []

    def add_expense(self, amount: float, category: str, description: str, date: str):
        expense = Expense(amount, category, description, date)
        self.expenses.append(expense)
        return expense

    def remove_expense(self, index: int):
        try:
            removed = self.expenses.pop(index)
            return removed
        except IndexError:
            print(f'no expense at index {index}')
            return None

    def list_expenses(self):
        if self.expenses:
            for e in self.expenses:
                print(e)

    def total(self, category=None):
        amount_list = []
        if category is None:
            for e in self.expenses:
                amount_list.append(e.amount)
        elif category:
            for e in self.expenses:
                if e.category == category:
                    amount_list.append(e.amount)
        return sum(amount_list)

    def total_by_category(self):
        totals = {}
        for e in self.expenses:
            totals[e.category] = totals.get(e.category, 0) + e.amount
        return totals

    def save_to_file(self, filename):
        save_expenses(self.expenses, filename)

    def load_from_file(self, filename):
        self.expenses = load_expenses(filename)

