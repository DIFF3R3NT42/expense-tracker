class Expense:
    def __init__(self, amount: float, category: str, description: str, date: str):
        self.amount = amount
        self.category = category
        self.description = description
        self.date = date

    def __repr__(self):
        return (
            f'Expense amount={self.amount!r}'
            f'Category = {self.category!r}'
            f'Date = {self.date!r}'
            f'Description = {self.description!r}'
        )

    def to_dict(self):
        return {
            'amount': self.amount,
            'category': self.category,
            'date': self.date,
            'description': self.description,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            amount=data['amount'],
            category=data['category'],
            date=data['date'],
            description=data['description']
        )
