import json
import os
from models.budget import Budget

class BudgetService:
    """Service to handle business logic for monthly budgets."""

    def __init__(self, data_file="data/budget.json"):
        self.data_file = data_file
        self._ensure_data_file_exists()

    def _ensure_data_file_exists(self):
        """Ensure the data directory and JSON file exist."""
        os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
        if not os.path.exists(self.data_file):
            with open(self.data_file, 'w') as f:
                json.dump([], f)

    def _load_budgets(self):
        """Load budgets from the JSON file."""
        try:
            with open(self.data_file, 'r') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def _save_budgets(self, budgets):
        """Save budgets list to the JSON file."""
        with open(self.data_file, 'w') as f:
            json.dump(budgets, f, indent=4)

    def set_budget(self, month, budget_amount):
        """Set a new budget for a given month."""
        budgets = self._load_budgets()
        
        # Check if budget already exists for this month
        for b in budgets:
            if b.get("month") == month:
                raise ValueError(f"Budget for {month} already exists. Please use update.")
                
        new_budget = Budget(month, budget_amount)
        budgets.append(new_budget.to_dict())
        
        self._save_budgets(budgets)
        return new_budget

    def update_budget(self, month, budget_amount):
        """Update an existing budget for a given month."""
        budgets = self._load_budgets()
        updated = False
        
        for b in budgets:
            if b.get("month") == month:
                b["budget_amount"] = budget_amount
                updated = True
                break
                
        if not updated:
            raise ValueError(f"No budget found for {month}.")
            
        self._save_budgets(budgets)
        return True

    def view_budget(self, month=None):
        """View all budgets or a specific month's budget."""
        budgets_data = self._load_budgets()
        budgets = [Budget.from_dict(b) for b in budgets_data]
        
        print(f"{'Month':<15} {'Budget Amount':<15}")
        found = False
        
        for b in budgets:
            if month is None or b.month == month:
                print(f"{b.month:<15} {b.budget_amount:<15}")
                found = True
                
        if not found and month:
            print(f"No budget set for {month}.")
            
        return budgets
