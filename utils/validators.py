import re
import datetime

def validate_email(email):
    """Phase 12: Validate email format using regex."""
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    if not re.match(pattern, email):
        raise ValueError("Invalid email format.")
    return True

def validate_amount(amount):
    """Phase 12: Validate that amount is a positive number."""
    try:
        amount_val = float(amount)
        if amount_val < 0:
            raise ValueError("Amount cannot be negative.")
        return amount_val
    except ValueError:
        raise ValueError("Amount must be a valid number.")

def validate_date(date_str):
    """Phase 12: Validate that date is in YYYY-MM-DD format."""
    try:
        datetime.datetime.strptime(date_str, "%Y-%m-%d")
        return True
    except ValueError:
        raise ValueError("Incorrect date format, should be YYYY-MM-DD")
