import pytest
from expense_tracker.tracker import ExpenseTracker


@pytest.fixture
def tracker():
    return ExpenseTracker()


@pytest.fixture
def tracker_with_expenses():
    t = ExpenseTracker()
    t.add_expense(20, "food", "lunch", "2026-08-01")
    t.add_expense(15, "transport", "bus", "2026-08-02")
    t.add_expense(30, "food", "dinner", "2026-08-03")
    return t


# --- add_expense ---

def test_add_expense_appends_to_list(tracker):
    tracker.add_expense(20, "food", "lunch", "2026-08-01")
    assert len(tracker.expenses) == 1


def test_add_expense_returns_the_created_expense(tracker):
    result = tracker.add_expense(20, "food", "lunch", "2026-08-01")
    assert result.amount == 20
    assert result.category == "food"
    assert result.description == "lunch"
    assert result.date == "2026-08-01"


# --- remove_expense ---

def test_remove_expense_removes_correct_item(tracker_with_expenses):
    removed = tracker_with_expenses.remove_expense(0)
    assert removed.category == "food"
    assert removed.description == "lunch"
    assert len(tracker_with_expenses.expenses) == 2


def test_remove_expense_with_invalid_index_returns_none(tracker_with_expenses):
    result = tracker_with_expenses.remove_expense(99)
    assert result is None
    assert len(tracker_with_expenses.expenses) == 3  # nothing was removed


# --- total ---

def test_total_with_no_expenses_is_zero(tracker):
    assert tracker.total() == 0


def test_total_sums_all_expenses(tracker_with_expenses):
    assert tracker_with_expenses.total() == 65


def test_total_filtered_by_category(tracker_with_expenses):
    assert tracker_with_expenses.total("food") == 50
    assert tracker_with_expenses.total("transport") == 15


def test_total_for_category_with_no_matches_is_zero(tracker_with_expenses):
    assert tracker_with_expenses.total("rent") == 0


# --- total_by_category ---

def test_total_by_category_groups_correctly(tracker_with_expenses):
    result = tracker_with_expenses.total_by_category()
    assert result == {"food": 50, "transport": 15}


def test_total_by_category_with_no_expenses_is_empty_dict(tracker):
    assert tracker.total_by_category() == {}


# --- save_to_file / load_from_file ---

def test_save_and_load_round_trip(tracker_with_expenses, tmp_path):
    filename = tmp_path / "expenses.json"

    tracker_with_expenses.save_to_file(filename)

    new_tracker = ExpenseTracker()
    new_tracker.load_from_file(filename)

    assert len(new_tracker.expenses) == 3
    assert new_tracker.total() == 65
    assert new_tracker.expenses[0].category == "food"