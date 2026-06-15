import os
import datetime

class LoggerService:
    """Service to handle activity logging to a text file."""

    def __init__(self, log_file="logs/activity.log"):
        self.log_file = log_file
        self._ensure_log_file_exists()

    def _ensure_log_file_exists(self):
        """Ensure the log directory and file exist."""
        os.makedirs(os.path.dirname(self.log_file), exist_ok=True)
        if not os.path.exists(self.log_file):
            with open(self.log_file, 'w') as f:
                f.write("--- Finance Manager Activity Log ---\n")

    def log_activity(self, message):
        """Step 19: Append an activity message to the log file."""
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(self.log_file, 'a') as f:
            f.write(f"[{timestamp}] {message}\n")
