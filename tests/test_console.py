#!/usr/bin/python3
"""Test the command interpreter."""
import unittest
from io import StringIO
from unittest.mock import patch

from console import HBNBCommand


class TestConsole(unittest.TestCase):
    """Check the messages and exits of the console."""

    def run_command(self, line):
        """Run one command and return what it printed."""
        with patch("sys.stdout", new_callable=StringIO) as out:
            HBNBCommand().onecmd(line)
        return out.getvalue().strip()

    def test_errors(self):
        """Check the error messages for bad arguments."""
        cases = {
            "create": "** class name missing **",
            "create MyModel": "** class doesn't exist **",
            "show User": "** instance id missing **",
            "destroy User 1212": "** no instance found **",
        }
        for line, message in cases.items():
            self.assertEqual(self.run_command(line), message)

    def test_quit(self):
        """Check that quit stops the interpreter."""
        self.assertTrue(HBNBCommand().onecmd("quit"))


if __name__ == "__main__":
    unittest.main()