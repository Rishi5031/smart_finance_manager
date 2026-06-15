class User:
    """User model representing a user in the finance manager."""
    
    def __init__(self, id, name, email, password):
        """Constructor to initialize the User object."""
        self.id = id
        self.name = name
        self.email = email
        self.password = password

    def to_dict(self):
        """Convert the User object into a dictionary representation."""
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "password": self.password
        }

    @classmethod
    def from_dict(cls, data):
        """Create a User object from a dictionary."""
        return cls(
            id=data.get("id"),
            name=data.get("name"),
            email=data.get("email"),
            password=data.get("password")
        )
