"""Tests for the User model."""

import pytest
from src.models.user import User


class TestUser:
    def test_create_user(self):
        user = User(username="alice", email="alice@example.com")
        assert user.username == "alice"
        assert user.email == "alice@example.com"
        assert user.is_active is True
        assert user.full_name is None

    def test_create_user_with_full_name(self):
        user = User(username="alice", email="alice@example.com", full_name="Alice Smith")
        assert user.full_name == "Alice Smith"

    def test_empty_username_raises(self):
        with pytest.raises(ValueError, match="Username cannot be empty"):
            User(username="", email="alice@example.com")

    def test_invalid_email_raises(self):
        with pytest.raises(ValueError, match="Invalid email"):
            User(username="alice", email="invalid")

    def test_empty_email_raises(self):
        with pytest.raises(ValueError, match="Invalid email"):
            User(username="alice", email="")

    def test_display_name_with_full_name(self):
        user = User(username="alice", email="alice@example.com", full_name="Alice Smith")
        assert user.display_name == "Alice Smith"

    def test_display_name_without_full_name(self):
        user = User(username="alice", email="alice@example.com")
        assert user.display_name == "alice"

    def test_deactivate(self):
        user = User(username="alice", email="alice@example.com")
        user.deactivate()
        assert user.is_active is False

    def test_activate(self):
        user = User(username="alice", email="alice@example.com", is_active=False)
        user.activate()
        assert user.is_active is True

    def test_update_email(self):
        user = User(username="alice", email="alice@example.com")
        user.update_email("newalice@example.com")
        assert user.email == "newalice@example.com"

    def test_update_email_invalid_raises(self):
        user = User(username="alice", email="alice@example.com")
        with pytest.raises(ValueError, match="Invalid email"):
            user.update_email("bad-email")

    def test_update_email_empty_raises(self):
        user = User(username="alice", email="alice@example.com")
        with pytest.raises(ValueError, match="Invalid email"):
            user.update_email("")

    def test_update_full_name(self):
        user = User(username="alice", email="alice@example.com")
        user.update_full_name("Alice Wonderland")
        assert user.full_name == "Alice Wonderland"

    def test_update_full_name_empty_clears(self):
        user = User(username="alice", email="alice@example.com", full_name="Alice")
        user.update_full_name("")
        assert user.full_name is None

    def test_str_active(self):
        user = User(username="alice", email="alice@example.com")
        result = str(user)
        assert "alice" in result
        assert "alice@example.com" in result
        assert "active" in result

    def test_str_inactive(self):
        user = User(username="alice", email="alice@example.com", is_active=False)
        result = str(user)
        assert "inactive" in result
