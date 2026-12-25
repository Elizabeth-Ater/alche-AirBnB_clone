#!/usr/bin/python3
"""Test the Place model."""
import unittest

from models.base_model import BaseModel
from models.place import Place


class TestPlace(unittest.TestCase):
    """Check the behaviour of the Place class."""

    def test_inheritance(self):
        """Check that Place inherits from BaseModel."""
        self.assertTrue(issubclass(Place, BaseModel))

    def test_defaults(self):
        """Check the default value of each class attribute."""
        self.assertEqual(Place.city_id, "")
        self.assertEqual(Place.user_id, "")
        self.assertEqual(Place.name, "")
        self.assertEqual(Place.description, "")
        self.assertEqual(Place.number_rooms, 0)
        self.assertEqual(Place.number_bathrooms, 0)
        self.assertEqual(Place.max_guest, 0)
        self.assertEqual(Place.price_by_night, 0)
        self.assertEqual(Place.latitude, 0.0)
        self.assertEqual(Place.longitude, 0.0)
        self.assertEqual(Place.amenity_ids, [])

    def test_to_dict(self):
        """Check that the dictionary records the class name."""
        self.assertEqual(Place().to_dict()["__class__"], "Place")


if __name__ == "__main__":
    unittest.main()