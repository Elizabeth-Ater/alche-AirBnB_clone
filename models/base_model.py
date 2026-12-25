#!/usr/bin/python3
"""Define the BaseModel class shared by every model."""
import uuid
from datetime import datetime

from models import storage


class BaseModel:
    """Provide the common attributes and methods of all models."""

    def __init__(self, *args, **kwargs):
        """Initialize a new instance or rebuild one from a dictionary."""
        if kwargs:
            for key, value in kwargs.items():
                if key == "__class__":
                    continue
                if key in ("created_at", "updated_at"):
                    value = datetime.fromisoformat(value)
                setattr(self, key, value)
        else:
            self.id = str(uuid.uuid4())
            self.created_at = datetime.now()
            self.updated_at = self.created_at
            storage.new(self)

    def __str__(self):
        """Return the readable string representation of the instance."""
        return "[{}] ({}) {}".format(
            type(self).__name__, self.id, self.__dict__)

    def save(self):
        """Update the modification time and save all objects to file."""
        self.updated_at = datetime.now()
        storage.save()

    def to_dict(self):
        """Return a dictionary representation suitable for JSON."""
        data = dict(self.__dict__)
        data["__class__"] = type(self).__name__
        data["created_at"] = self.created_at.isoformat()
        data["updated_at"] = self.updated_at.isoformat()
        return data