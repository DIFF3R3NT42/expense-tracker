from expense_tracker.tracker import ExpenseTracker

DATA_FILE = "data/expenses.json"


def print_menu():
    print("\n--- Expense Tracker ---")
    print("1. Add expense")
    print("2. List expenses")
    print("3. Remove expense")
    print("4. Show total")
    print("5. Show total by category")
    print("6. Save to file")
    print("7. Load from file")
    print("8. Exit")


def add_expense_flow(tracker):
    try:
        amount = float(input("Amount: "))
    except ValueError:
        print("Invalid amount, please enter a number.")
        return
    category = input("Category: ")
    description = input("Description: ")
    date = input("Date (e.g. 2026-08-13): ")

    new_expense = tracker.add_expense(amount, category, description, date)
    print(f"Added: {new_expense}")


def remove_expense_flow(tracker):
    tracker.list_expenses()
    if not tracker.expenses:
        return
    try:
        index = int(input("Index to remove: "))
    except ValueError:
        print("Invalid index, please enter a number.")
        return

    removed = tracker.remove_expense(index)
    if removed:
        print(f"Removed: {removed}")


def show_total_flow(tracker):
    category = input("Category (leave blank for overall total): ").strip()
    if category == "":
        print(f"Total: {tracker.total():.2f}")
    else:
        print(f"Total for {category}: {tracker.total(category):.2f}")


def show_total_by_category_flow(tracker):
    totals = tracker.total_by_category()
    if not totals:
        print("No expenses recorded yet.")
        return
    for category, amount in totals.items():
        print(f"{category}: {amount:.2f}")


def save_flow(tracker):
    tracker.save_to_file(DATA_FILE)
    print(f"Saved to {DATA_FILE}")


def load_flow(tracker):
    try:
        tracker.load_from_file(DATA_FILE)
        print(f"Loaded from {DATA_FILE}")
    except FileNotFoundError:
        print("No saved file found yet.")


def main():
    tracker = ExpenseTracker()

    actions = {
        "1": add_expense_flow,
        "2": lambda t: t.list_expenses(),
        "3": remove_expense_flow,
        "4": show_total_flow,
        "5": show_total_by_category_flow,
        "6": save_flow,
        "7": load_flow,
    }

    while True:
        print_menu()
        choice = input("Choose an option: ").strip()

        if choice == "8":
            print("Goodbye!")
            break

        action = actions.get(choice)
        if action is None:
            print("Invalid option, try again.")
            continue

        action(tracker)


if __name__ == "__main__":
    main()