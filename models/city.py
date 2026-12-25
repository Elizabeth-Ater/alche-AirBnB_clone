#!/usr/bin/python3
"""Define the City model of the application."""
from models.base_model import BaseModel


class City(BaseModel):
    """Represent a city inside a state."""

    state_id = ""
    name = ""