import pytest
from expense_tracker.expense import Expense


@pytest.fixture
def sample_expense():
    return Expense(2.25, 'work', 'work spending for office consumables', '01-01-2026')


def test_expense_stores_attributes_correctly(sample_expense):
    assert sample_expense.amount == 2.25
    assert sample_expense.category == 'work'
    assert sample_expense.description == 'work spending for office consumables'
    assert sample_expense.date == '01-01-2026'


def test_to_dict_returns_correct_dictionary(sample_expense):
    result = sample_expense.to_dict()
    assert result == {
        'amount': 2.25,
        'category': 'work',
        'date': '01-01-2026',
        'description': 'work spending for office consumables'
        
    }


def test_from_dict_rebuilds_expense_correctly():
    data = {'amount': 2.25, 'category': 'work', 'date': '01-01-2026', 'description': 'work spending for office consumables'}
    result = Expense.from_dict(data)
    assert result.amount == 2.25
    assert result.category == 'work'
    assert result.date == '01-01-2026'
    assert result.description == 'work spending for office consumables'
