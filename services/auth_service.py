import json
import os
import re
import uuid
from models.user import User

class AuthService:
    """Service to handle user authentication and registration."""

    def __init__(self, data_file="data/users.json"):
        self.data_file = data_file
        self._ensure_data_file_exists()

    def _ensure_data_file_exists(self):
        """Ensure the data directory and JSON file exist."""
        os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
        if not os.path.exists(self.data_file):
            with open(self.data_file, 'w') as f:
                json.dump([], f)

    def validate_email(self, email):
        """Email validation using centralized validators and checking duplicates."""
        from utils.validators import validate_email as validate_email_format
        
        # 1. Centralized regex validation
        validate_email_format(email)
        
        # 2. Check if email already exists
        users = self._load_users()
        for user_data in users:
            if user_data.get("email") == email:
                raise ValueError("Email already registered.")
        return True

    def _load_users(self):
        """Load users from the JSON file."""
        try:
            with open(self.data_file, 'r') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            # Return an empty list if file is missing or invalid
            return []

    def _save_users(self, users):
        """Save users list to the JSON file."""
        with open(self.data_file, 'w') as f:
            json.dump(users, f, indent=4)

    def register_user(self, name, email, password):
        """Register a new user and save to JSON."""
        # Validate email before proceeding
        self.validate_email(email)
        
        # Create new User object (generating a UUID for id)
        user_id = str(uuid.uuid4())
        new_user = User(id=user_id, name=name, email=email, password=password)
        
        # Load existing users, add new user, and save
        users = self._load_users()
        users.append(new_user.to_dict())
        self._save_users(users)
        
        return new_user

    def login_user(self, email, password):
        """Login a user by verifying email and password."""
        users = self._load_users()
        
        # Searching JSON data for the user
        user_data = None
        for u in users:
            if u.get("email") == email:
                user_data = u
                break
                
        # Exception handling for missing email or incorrect password
        if not user_data:
            raise ValueError("Invalid email: User not found.")
            
        if user_data.get("password") != password:
            raise ValueError("Invalid password.")
            
        # Return the User object using the from_dict method we built earlier
        return User.from_dict(user_data)
