import json
import os
from models.expense import Expense

class ExpenseService:
    """Service to handle CRUD operations for expenses."""

    def __init__(self, data_file="data/expenses.json"):
        self.data_file = data_file
        self._ensure_data_file_exists()

    def _ensure_data_file_exists(self):
        """Ensure the data directory and JSON file exist."""
        os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
        if not os.path.exists(self.data_file):
            with open(self.data_file, 'w') as f:
                json.dump([], f)

    def _load_expenses(self):
        """Load expenses from the JSON file."""
        try:
            with open(self.data_file, 'r') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def _save_expenses(self, expenses):
        """Save expenses list to the JSON file."""
        with open(self.data_file, 'w') as f:
            json.dump(expenses, f, indent=4)

    def _generate_id(self, expenses):
        """Generate an auto-incrementing integer ID."""
        if not expenses:
            return 1
        return max(exp.get("expense_id", 0) for exp in expenses) + 1

    def add_expense(self, amount, category, description, date=None):
        """Step 7: Add a new expense and save to JSON."""
        expenses = self._load_expenses()
        expense_id = self._generate_id(expenses)
        
        new_expense = Expense(expense_id, amount, category, description, date)
        expenses.append(new_expense.to_dict())
        
        self._save_expenses(expenses)
        return new_expense

    def view_expenses(self):
        """Step 8: View expenses with formatted output."""
        expenses_data = self._load_expenses()
        expenses = [Expense.from_dict(e) for e in expenses_data]
        
        # Displaying with formatted columns
        print(f"{'ID':<5} {'Category':<15} {'Amount':<10}")
        for exp in expenses:
            print(f"{exp.expense_id:<5} {exp.category:<15} {exp.amount:<10}")
            
        return expenses

    def update_expense(self, expense_id, amount=None, category=None, description=None):
        """Step 9: Update an existing expense by searching the list."""
        expenses = self._load_expenses()
        updated = False
        
        for exp in expenses:
            if exp.get("expense_id") == expense_id:
                if amount is not None:
                    exp["amount"] = amount
                if category is not None:
                    exp["category"] = category
                if description is not None:
                    exp["description"] = description
                updated = True
                break
                
        if not updated:
            raise ValueError(f"Expense with ID {expense_id} not found.")
            
        self._save_expenses(expenses)
        return True

    def delete_expense(self, expense_id):
        """Step 10: Delete an expense through list manipulation."""
        expenses = self._load_expenses()
        
        # Keep expenses that do NOT match the ID we want to delete
        new_expenses = [exp for exp in expenses if exp.get("expense_id") != expense_id]
        
        if len(expenses) == len(new_expenses):
            raise ValueError(f"Expense with ID {expense_id} not found.")
            
        self._save_expenses(new_expenses)
        return True

    def search_by_category(self, category):
        """Phase 9: Search By Category (Filtering Data)."""
        expenses = self._load_expenses()
        return [exp for exp in expenses if exp.get("category", "").lower() == category.lower()]

    def search_by_date(self, date):
        """Phase 9: Search By Date (Search Algorithms)."""
        expenses = self._load_expenses()
        return [exp for exp in expenses if exp.get("date") == date]

    def search_by_amount_range(self, min_amt, max_amt):
        """Phase 9: Search By Amount Range (Conditions and loops)."""
        expenses = self._load_expenses()
        results = []
        for exp in expenses:
            amount = exp.get("amount", 0)
            if min_amt <= amount <= max_amt:
                results.append(exp)
        return results
