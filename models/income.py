import datetime

class Income:
    """Income model representing a single financial income."""
    
    def __init__(self, income_id, source, amount, date=None):
        self.income_id = income_id
        self.source = source
        self.amount = amount
        # Default to today's date if none is provided
        self.date = date if date else datetime.date.today().isoformat()

    def to_dict(self):
        """Convert the Income object into a dictionary representation."""
        return {
            "income_id": self.income_id,
            "source": self.source,
            "amount": self.amount,
            "date": self.date
        }

    @classmethod
    def from_dict(cls, data):
        """Create an Income object from a dictionary."""
        return cls(
            income_id=data.get("income_id"),
            source=data.get("source"),
            amount=data.get("amount"),
            date=data.get("date")
        )
