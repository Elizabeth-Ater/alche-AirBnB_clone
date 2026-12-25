#!/usr/bin/python3
"""Test the Review model."""
import unittest

from models.base_model import BaseModel
from models.review import Review


class TestReview(unittest.TestCase):
    """Check the behaviour of the Review class."""

    def test_inheritance(self):
        """Check that Review inherits from BaseModel."""
        self.assertTrue(issubclass(Review, BaseModel))

    def test_defaults(self):
        """Check the default value of each class attribute."""
        self.assertEqual(Review.place_id, "")
        self.assertEqual(Review.user_id, "")
        self.assertEqual(Review.text, "")

    def test_to_dict(self):
        """Check that the dictionary records the class name."""
        self.assertEqual(Review().to_dict()["__class__"], "Review")


if __name__ == "__main__":
    unittest.main()