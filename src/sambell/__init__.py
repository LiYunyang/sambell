"""Locate Sambell's scientific workflows and assets."""

from pathlib import Path

from . import skills


def skills_path() -> Path:
    """Return the directory containing the Sambell workflow skills."""
    return Path(skills.__file__).resolve().parent
