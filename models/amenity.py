#!/usr/bin/python3
"""Define the Amenity model of the application."""
from models.base_model import BaseModel


class Amenity(BaseModel):
    """Represent an amenity of a place."""

    name = ""