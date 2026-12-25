#!/usr/bin/python3
"""Test the User model."""
import unittest

from models.base_model import BaseModel
from models.user import User


class TestUser(unittest.TestCase):
    """Check the behaviour of the User class."""

    def test_inheritance(self):
        """Check that User inherits from BaseModel."""
        self.assertTrue(issubclass(User, BaseModel))

    def test_defaults(self):
        """Check the default value of each class attribute."""
        self.assertEqual(User.email, "")
        self.assertEqual(User.password, "")
        self.assertEqual(User.first_name, "")
        self.assertEqual(User.last_name, "")

    def test_to_dict(self):
        """Check that the dictionary records the class name."""
        self.assertEqual(User().to_dict()["__class__"], "User")


if __name__ == "__main__":
    unittest.main()