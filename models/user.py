#!/usr/bin/python3
"""Define the User model of the application."""
from models.base_model import BaseModel


class User(BaseModel):
    """Represent a user of the application."""

    email = ""
    password = ""
    first_name = ""
    last_name = ""