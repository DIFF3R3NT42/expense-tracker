import pytest
from expense_tracker.expense import Expense



def test_expense_stores_attributes_correctly():
    test_expense_value = Expense(
        2.25, 'work',
        'work spending for office consumables',
        '01-01-2026'
    )
    pytest.skip("not implemented yet")


def test_to_dict_returns_correct_dictionary():
    pytest.skip("not implemented yet")


def test_from_dict_rebuilds_expense_correctly():
    pytest.skip("not implemented yet")
