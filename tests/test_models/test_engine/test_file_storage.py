#!/usr/bin/python3
"""Test the FileStorage engine."""
import os
import tempfile
import unittest
from unittest.mock import patch

from models import storage
from models.engine.file_storage import FileStorage
from models.user import User


class TestFileStorage(unittest.TestCase):
    """Check saving and reloading of objects."""

    def setUp(self):
        """Use an empty object list and a temporary file."""
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = os.path.join(folder.name, "file.json")
        for name, value in (("file_path", self.path), ("objects", {})):
            patcher = patch.object(
                FileStorage, "_FileStorage__" + name, value)
            patcher.start()
            self.addCleanup(patcher.stop)

    def test_new_and_all(self):
        """Check that a new object is stored under the right key."""
        user = User()
        self.assertIs(storage.all()["User." + user.id], user)

    def test_save_and_reload(self):
        """Check that a saved object is loaded back with its class."""
        user = User()
        user.save()
        storage.all().clear()
        storage.reload()
        loaded = storage.all()["User." + user.id]
        self.assertIsInstance(loaded, User)
        self.assertEqual(loaded.to_dict(), user.to_dict())

    def test_reload_without_file(self):
        """Check that a missing file raises no exception."""
        storage.reload()
        self.assertEqual(storage.all(), {})


if __name__ == "__main__":
    unittest.main()