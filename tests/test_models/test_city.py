#!/usr/bin/python3
"""Test the City model."""
import unittest

from models.base_model import BaseModel
from models.city import City


class TestCity(unittest.TestCase):
    """Check the behaviour of the City class."""

    def test_inheritance(self):
        """Check that City inherits from BaseModel."""
        self.assertTrue(issubclass(City, BaseModel))

    def test_defaults(self):
        """Check the default value of each class attribute."""
        self.assertEqual(City.state_id, "")
        self.assertEqual(City.name, "")

    def test_to_dict(self):
        """Check that the dictionary records the class name."""
        self.assertEqual(City().to_dict()["__class__"], "City")


if __name__ == "__main__":
    unittest.main()