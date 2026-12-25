#!/usr/bin/python3
"""Test the BaseModel class."""
import unittest
from datetime import datetime

from models.base_model import BaseModel


class TestBaseModel(unittest.TestCase):
    """Check the behaviour of the BaseModel class."""

    def test_unique_ids(self):
        """Check that two instances have different string ids."""
        first, second = BaseModel(), BaseModel()
        self.assertIsInstance(first.id, str)
        self.assertNotEqual(first.id, second.id)

    def test_str(self):
        """Check the format of the string representation."""
        obj = BaseModel()
        expected = "[BaseModel] ({}) {}".format(obj.id, obj.__dict__)
        self.assertEqual(str(obj), expected)

    def test_to_dict(self):
        """Check that dates become strings in the dictionary."""
        obj = BaseModel()
        data = obj.to_dict()
        self.assertEqual(data["__class__"], "BaseModel")
        self.assertEqual(data["created_at"], obj.created_at.isoformat())
        self.assertIsNot(data, obj.__dict__)

    def test_from_dict(self):
        """Check that an instance can be rebuilt from a dictionary."""
        obj = BaseModel()
        copy = BaseModel(**obj.to_dict())
        self.assertIsNot(obj, copy)
        self.assertEqual(obj.__dict__, copy.__dict__)
        self.assertIsInstance(copy.created_at, datetime)
        self.assertNotIn("__class__", copy.__dict__)


if __name__ == "__main__":
    unittest.main()