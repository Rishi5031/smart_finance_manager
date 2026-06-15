import csv
import os
from services.expense_service import ExpenseService

class CsvService:
    """Service to handle reading and writing CSV files."""

    def __init__(self, export_file="exports/expenses.csv"):
        self.export_file = export_file
        self.expense_service = ExpenseService()
        os.makedirs(os.path.dirname(self.export_file), exist_ok=True)

    def export_expenses(self):
        """Step 20: Export Expenses to CSV."""
        expenses = self.expense_service._load_expenses()
        
        # CSV Writer
        with open(self.export_file, mode='w', newline='') as file:
            writer = csv.writer(file)
            # Write header
            writer.writerow(['Date', 'Category', 'Amount'])
            
            # Write data row by row
            for exp in expenses:
                writer.writerow([
                    exp.get('date', 'N/A'), 
                    exp.get('category', 'N/A'), 
                    exp.get('amount', 0)
                ])
                
        return self.export_file

    def import_expenses(self):
        """Step 21: Import Expenses from CSV into JSON database."""
        if not os.path.exists(self.export_file):
            raise FileNotFoundError(f"CSV file {self.export_file} not found. Please export first.")
            
        imported_count = 0
        
        # CSV Reader
        with open(self.export_file, mode='r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                try:
                    amount = float(row.get('Amount', 0))
                    category = row.get('Category', 'Unknown')
                    date = row.get('Date')
                    
                    # Insert into expenses.json via the ExpenseService
                    self.expense_service.add_expense(
                        amount=amount, 
                        category=category, 
                        description="Imported via CSV", 
                        date=date
                    )
                    imported_count += 1
                except ValueError:
                    continue # Skip any rows with invalid data
                    
        return imported_count
