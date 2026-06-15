import json
import os
from models.income import Income

class IncomeService:
    """Service to handle CRUD operations for income."""

    def __init__(self, data_file="data/income.json"):
        self.data_file = data_file
        self._ensure_data_file_exists()

    def _ensure_data_file_exists(self):
        """Ensure the data directory and JSON file exist."""
        os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
        if not os.path.exists(self.data_file):
            with open(self.data_file, 'w') as f:
                json.dump([], f)

    def _load_incomes(self):
        """Load incomes from the JSON file."""
        try:
            with open(self.data_file, 'r') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def _save_incomes(self, incomes):
        """Save incomes list to the JSON file."""
        with open(self.data_file, 'w') as f:
            json.dump(incomes, f, indent=4)

    def _generate_id(self, incomes):
        """Generate an auto-incrementing integer ID."""
        if not incomes:
            return 1
        return max(inc.get("income_id", 0) for inc in incomes) + 1

    def add_income(self, source, amount, date=None):
        """Add a new income and save to JSON."""
        incomes = self._load_incomes()
        income_id = self._generate_id(incomes)
        
        new_income = Income(income_id, source, amount, date)
        incomes.append(new_income.to_dict())
        
        self._save_incomes(incomes)
        return new_income

    def view_incomes(self):
        """View incomes with formatted output."""
        incomes_data = self._load_incomes()
        incomes = [Income.from_dict(i) for i in incomes_data]
        
        # Displaying with formatted columns
        print(f"{'ID':<5} {'Source':<15} {'Amount':<10}")
        for inc in incomes:
            print(f"{inc.income_id:<5} {inc.source:<15} {inc.amount:<10}")
            
        return incomes

    def update_income(self, income_id, source=None, amount=None):
        """Update an existing income by searching the list."""
        incomes = self._load_incomes()
        updated = False
        
        for inc in incomes:
            if inc.get("income_id") == income_id:
                if source is not None:
                    inc["source"] = source
                if amount is not None:
                    inc["amount"] = amount
                updated = True
                break
                
        if not updated:
            raise ValueError(f"Income with ID {income_id} not found.")
            
        self._save_incomes(incomes)
        return True

    def delete_income(self, income_id):
        """Delete an income through list manipulation."""
        incomes = self._load_incomes()
        
        # Keep incomes that do NOT match the ID we want to delete
        new_incomes = [inc for inc in incomes if inc.get("income_id") != income_id]
        
        if len(incomes) == len(new_incomes):
            raise ValueError(f"Income with ID {income_id} not found.")
            
        self._save_incomes(new_incomes)
        return True
