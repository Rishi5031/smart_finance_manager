class Budget:
    """Budget model representing a monthly budget."""
    
    def __init__(self, month, budget_amount):
        self.month = month
        self.budget_amount = budget_amount

    def to_dict(self):
        """Convert the Budget object into a dictionary representation."""
        return {
            "month": self.month,
            "budget_amount": self.budget_amount
        }

    @classmethod
    def from_dict(cls, data):
        """Create a Budget object from a dictionary."""
        return cls(
            month=data.get("month"),
            budget_amount=data.get("budget_amount")
        )
