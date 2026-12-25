#!/usr/bin/python3
"""Provide the command interpreter of the AirBnB clone."""
import cmd
import shlex

from models import storage


class HBNBCommand(cmd.Cmd):
    """Interpret the commands that manage the application objects."""

    prompt = "(hbnb) "

    def do_quit(self, line):
        """Quit command to exit the program"""
        return True

    def do_EOF(self, line):
        """EOF command to exit the program"""
        print()
        return True

    def emptyline(self):
        """Do nothing when an empty line is entered."""
        pass

    def parse(self, line):
        """Split a line into arguments, keeping quoted text together."""
        try:
            return shlex.split(line)
        except ValueError:
            return line.split()

    def check_class(self, args):
        """Print an error and return False if the class is not valid."""
        if not args:
            print("** class name missing **")
        elif args[0] not in storage.classes():
            print("** class doesn't exist **")
        else:
            return True
        return False

    def find_key(self, args):
        """Return the storage key of an instance or print an error."""
        if not self.check_class(args):
            return None
        if len(args) < 2:
            print("** instance id missing **")
            return None
        key = "{}.{}".format(args[0], args[1])
        if key not in storage.all():
            print("** no instance found **")
            return None
        return key

    def do_create(self, line):
        """Create an instance: create <class>"""
        args = self.parse(line)
        if self.check_class(args):
            obj = storage.classes()[args[0]]()
            obj.save()
            print(obj.id)

    def do_show(self, line):
        """Print an instance: show <class> <id>"""
        key = self.find_key(self.parse(line))
        if key:
            print(storage.all()[key])

    def do_destroy(self, line):
        """Delete an instance: destroy <class> <id>"""
        key = self.find_key(self.parse(line))
        if key:
            del storage.all()[key]
            storage.save()

    def do_all(self, line):
        """Print all instances: all [class]"""
        args = self.parse(line)
        if args and not self.check_class(args):
            return
        print([str(obj) for obj in storage.all().values()
               if not args or type(obj).__name__ == args[0]])

    def do_update(self, line):
        """Set an attribute: update <class> <id> <name> <value>"""
        args = self.parse(line)
        key = self.find_key(args)
        if not key:
            return
        if len(args) < 3:
            print("** attribute name missing **")
            return
        if len(args) < 4:
            print("** value missing **")
            return
        obj = storage.all()[key]
        name, value = args[2], args[3]
        if name in ("id", "created_at", "updated_at", "__class__"):
            return
        kind = type(getattr(obj, name, ""))
        if kind in (int, float):
            try:
                value = kind(value)
            except ValueError:
                return
        setattr(obj, name, value)
        obj.save()


if __name__ == '__main__':
    HBNBCommand().cmdloop()