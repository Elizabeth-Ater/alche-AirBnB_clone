#!/usr/bin/python3
"""Define the Review model of the application."""
from models.base_model import BaseModel


class Review(BaseModel):
    """Represent a review of a place."""

    place_id = ""
    user_id = ""
    text = ""