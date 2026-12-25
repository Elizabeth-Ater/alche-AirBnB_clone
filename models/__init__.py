#!/usr/bin/python3
"""Create the single storage instance used by the whole application."""
from models.engine.file_storage import FileStorage

storage = FileStorage()
storage.reload()