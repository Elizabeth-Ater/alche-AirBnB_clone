#!/usr/bin/python3
"""Define the engine that stores objects in a JSON file."""
import json


class FileStorage:
    """Serialize instances to a JSON file and load them back."""

    __file_path = "file.json"
    __objects = {}

    def classes(self):
        """Return the model classes indexed by their names."""
        from models.amenity import Amenity
        from models.base_model import BaseModel
        from models.city import City
        from models.place import Place
        from models.review import Review
        from models.state import State
        from models.user import User

        found = (Amenity, BaseModel, City, Place, Review, State, User)
        return {cls.__name__: cls for cls in found}

    def all(self):
        """Return the dictionary of all stored objects."""
        return FileStorage.__objects

    def new(self, obj):
        """Add an object under the key made of its class name and id."""
        key = "{}.{}".format(type(obj).__name__, obj.id)
        FileStorage.__objects[key] = obj

    def save(self):
        """Write all stored objects to the JSON file."""
        data = {k: v.to_dict() for k, v in FileStorage.__objects.items()}
        with open(FileStorage.__file_path, "w", encoding="utf-8") as f:
            json.dump(data, f)

    def reload(self):
        """Load objects from the JSON file if the file exists."""
        try:
            with open(FileStorage.__file_path, encoding="utf-8") as f:
                data = json.load(f)
        except FileNotFoundError:
            return
        classes = self.classes()
        for key, value in data.items():
            FileStorage.__objects[key] = classes[value["__class__"]](**value)