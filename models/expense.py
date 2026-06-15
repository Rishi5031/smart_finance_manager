import datetime

class Expense:
    """Expense model representing a single financial expense."""
    
    def __init__(self, expense_id, amount, category, description, date=None):
        self.expense_id = expense_id
        self.amount = amount
        self.category = category
        self.description = description
        # Default to today's date if none is provided
        self.date = date if date else datetime.date.today().isoformat()

    def to_dict(self):
        """Convert the Expense object into a dictionary representation."""
        return {
            "expense_id": self.expense_id,
            "amount": self.amount,
            "category": self.category,
            "description": self.description,
            "date": self.date
        }

    @classmethod
    def from_dict(cls, data):
        """Create an Expense object from a dictionary."""
        return cls(
            expense_id=data.get("expense_id"),
            amount=data.get("amount"),
            category=data.get("category"),
            description=data.get("description"),
            date=data.get("date")
        )
