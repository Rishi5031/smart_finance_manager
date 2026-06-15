import asyncio
import sys

from services.expense_service import ExpenseService
from services.income_service import IncomeService
from services.budget_service import BudgetService
from services.report_service import ReportService
from services.auth_service import AuthService
from services.logger_service import LoggerService
from services.csv_service import CsvService
from services.api_service import ApiService
from utils.validators import validate_amount, validate_date

def search_menu(expense_service):
    """Sub-menu for Phase 9 Search Features."""
    print("\n--- Search Expenses ---")
    print("1. Search by Category")
    print("2. Search by Date")
    print("3. Search by Amount Range")
    
    choice = input("Select search option (1-3): ")
    
    try:
        if choice == '1':
            cat = input("Enter category (e.g., Food): ")
            results = expense_service.search_by_category(cat)
            
        elif choice == '2':
            date_str = input("Enter date (YYYY-MM-DD): ")
            validate_date(date_str)
            results = expense_service.search_by_date(date_str)
            
        elif choice == '3':
            min_str = input("Enter minimum amount: ")
            max_str = input("Enter maximum amount: ")
            min_amt = validate_amount(min_str)
            max_amt = validate_amount(max_str)
            results = expense_service.search_by_amount_range(min_amt, max_amt)
        else:
            print("Invalid search choice.")
            return

        print(f"\n--- Search Results ({len(results)} found) ---")
        print(f"{'ID':<5} {'Date':<12} {'Category':<15} {'Amount':<10}")
        for exp in results:
            print(f"{exp.get('expense_id', 'N/A'):<5} {exp.get('date', 'N/A'):<12} {exp.get('category', 'N/A'):<15} {exp.get('amount', 0):<10}")
    
    except Exception as e:
        print(f"Search Error: {e}")

async def main_menu():
    expense_service = ExpenseService()
    income_service = IncomeService()
    budget_service = BudgetService()
    report_service = ReportService()
    auth_service = AuthService()
    logger = LoggerService()
    csv_service = CsvService()
    api_service = ApiService()
    
    logged_in_user = None

    while True:
        try: # Phase 12: Global Error Handling Loop
            print("\n--- Finance Manager ---")
            
            if not logged_in_user:
                print("1. Register")
                print("2. Login")
                print("3. Exit")
                choice = input("Select an option (1-3): ")
                
                if choice == '1':
                    name = input("Enter name: ")
                    email = input("Enter email: ")
                    password = input("Enter password: ")
                    try:
                        auth_service.register_user(name, email, password)
                        print("Registration successful!")
                    except ValueError as e:
                        print(f"Error: {e}")
                elif choice == '2':
                    email = input("Enter email: ")
                    password = input("Enter password: ")
                    try:
                        logged_in_user = auth_service.login_user(email, password)
                        print(f"Welcome, {logged_in_user.name}!")
                        logger.log_activity(f"User Logged In: {email}")
                    except ValueError as e:
                        print(f"Error: {e}")
                elif choice == '3':
                    print("Goodbye!")
                    break
                else:
                    print("Invalid choice.")
                continue

            print(f"\n--- Dashboard ({logged_in_user.name}) ---")
            print("1. Add Expense")
            print("2. View Expenses")
            print("3. Search Expenses")
            print("4. Add Income")
            print("5. View Reports")
            print("6. Live Financial Dashboard (Async API)")
            print("7. Export / Import Data (CSV)")
            print("8. Logout")
            
            choice = input("Select an option (1-8): ")
            
            if choice == '1':
                amount_str = input("Enter amount: ")
                amount = validate_amount(amount_str) # Phase 12 Input Validation
                category = input("Enter category: ")
                description = input("Enter description: ")
                expense_service.add_expense(amount, category, description)
                print("Expense added successfully!")
                logger.log_activity("Expense Added")
                    
            elif choice == '2':
                expense_service.view_expenses()
                
            elif choice == '3':
                search_menu(expense_service)

            elif choice == '4':
                source = input("Enter income source: ")
                amount_str = input("Enter amount: ")
                amount = validate_amount(amount_str) # Phase 12 Input Validation
                income_service.add_income(source, amount)
                print("Income added successfully!")

            elif choice == '5':
                report_service.generate_overall_report()
                report_service.generate_category_report()
                report_service.generate_monthly_report()

            elif choice == '6':
                # Phase 11: Triggering Async Code
                await api_service.fetch_dashboard_data()

            elif choice == '7':
                sub = input("Type 'E' to Export or 'I' to Import: ").upper()
                if sub == 'E':
                    file_path = csv_service.export_expenses()
                    print(f"Expenses exported to {file_path}")
                elif sub == 'I':
                    count = csv_service.import_expenses()
                    print(f"Successfully imported {count} expenses from CSV!")

            elif choice == '8':
                print("Logging out...")
                logged_in_user = None
            else:
                print("Invalid choice.")

        except FileNotFoundError as e:
            print(f"\n[Error] Missing File: {e}")
        except ValueError as e:
            print(f"\n[Error] Invalid Input: {e}")
        except Exception as e:
            print(f"\n[Unexpected Error] Something went wrong: {e}")
        finally:
            # Phase 12: Finally block demonstration
            pass 

if __name__ == "__main__":
    # Phase 11: asyncio entry point
    try:
        if sys.platform == 'win32':
            asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
        asyncio.run(main_menu())
    except KeyboardInterrupt:
        print("\nProgram terminated by user.")
