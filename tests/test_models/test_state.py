#!/usr/bin/python3
"""Test the State model."""
import unittest

from models.base_model import BaseModel
from models.state import State


class TestState(unittest.TestCase):
    """Check the behaviour of the State class."""

    def test_inheritance(self):
        """Check that State inherits from BaseModel."""
        self.assertTrue(issubclass(State, BaseModel))

    def test_defaults(self):
        """Check the default value of each class attribute."""
        self.assertEqual(State.name, "")

    def test_to_dict(self):
        """Check that the dictionary records the class name."""
        self.assertEqual(State().to_dict()["__class__"], "State")


if __name__ == "__main__":
    unittest.main()