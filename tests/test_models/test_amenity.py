#!/usr/bin/python3
"""Test the Amenity model."""
import unittest

from models.base_model import BaseModel
from models.amenity import Amenity


class TestAmenity(unittest.TestCase):
    """Check the behaviour of the Amenity class."""

    def test_inheritance(self):
        """Check that Amenity inherits from BaseModel."""
        self.assertTrue(issubclass(Amenity, BaseModel))

    def test_defaults(self):
        """Check the default value of each class attribute."""
        self.assertEqual(Amenity.name, "")

    def test_to_dict(self):
        """Check that the dictionary records the class name."""
        self.assertEqual(Amenity().to_dict()["__class__"], "Amenity")


if __name__ == "__main__":
    unittest.main()