"""User model."""

from dataclasses import dataclass, field
from typing import Optional
from datetime import datetime


@dataclass
class User:
    """Represents a user in the system."""

    username: str
    email: str
    created_at: datetime = field(default_factory=datetime.now)
    is_active: bool = True
    full_name: Optional[str] = None

    def __post_init__(self):
        if not self.username:
            raise ValueError("Username cannot be empty")
        if not self.email or "@" not in self.email:
            raise ValueError("Invalid email address")

    @property
    def display_name(self) -> str:
        """Return the display name (full_name if set, otherwise username)."""
        return self.full_name if self.full_name else self.username

    def deactivate(self) -> None:
        """Deactivate the user account."""
        self.is_active = False

    def activate(self) -> None:
        """Activate the user account."""
        self.is_active = True

    def update_email(self, new_email: str) -> None:
        """Update the user's email address.

        Raises:
            ValueError: If the email is invalid.
        """
        if not new_email or "@" not in new_email:
            raise ValueError("Invalid email address")
        self.email = new_email

    def update_full_name(self, name: str) -> None:
        """Update the user's full name."""
        self.full_name = name if name else None

    def __str__(self) -> str:
        status = "active" if self.is_active else "inactive"
        return f"User({self.username}, {self.email}, {status})"
