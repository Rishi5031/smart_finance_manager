from services.expense_service import ExpenseService
from services.income_service import IncomeService
from collections import defaultdict
import datetime

class ReportService:
    """Service to handle financial reporting and aggregation."""

    def __init__(self):
        self.expense_service = ExpenseService()
        self.income_service = IncomeService()

    def generate_overall_report(self):
        """Step 16: Total Income, Total Expense, Remaining Balance."""
        incomes = self.income_service._load_incomes()
        expenses = self.expense_service._load_expenses()
        
        total_income = sum(inc.get("amount", 0) for inc in incomes)
        total_expense = sum(exp.get("amount", 0) for exp in expenses)
        balance = total_income - total_expense
        
        print("\n--- Overall Report ---")
        print(f"Income  : {total_income}")
        print(f"Expense : {total_expense}")
        print(f"Balance : {balance}")

    def generate_category_report(self):
        """Step 17: Category-Wise Expense Report."""
        expenses = self.expense_service._load_expenses()
        category_totals = defaultdict(float)
        
        for exp in expenses:
            # Grouping by category
            category_totals[exp.get("category", "Unknown")] += exp.get("amount", 0)
            
        print("\n--- Category-Wise Report ---")
        for category, total in category_totals.items():
            print(f"{category:<10} : {total}")

    def generate_monthly_report(self):
        """Step 18: Monthly Expense Report."""
        expenses = self.expense_service._load_expenses()
        monthly_totals = defaultdict(float)
        
        for exp in expenses:
            date_str = exp.get("date", "")
            if date_str:
                # Assuming date_str is ISO format "YYYY-MM-DD"
                try:
                    date_obj = datetime.datetime.strptime(date_str, "%Y-%m-%d")
                    month_name = date_obj.strftime("%B")
                    monthly_totals[month_name] += exp.get("amount", 0)
                except ValueError:
                    monthly_totals["Unknown"] += exp.get("amount", 0)
                    
        print("\n--- Monthly Expense Report ---")
        for month, total in monthly_totals.items():
            print(f"{month:<10} : {total}")
