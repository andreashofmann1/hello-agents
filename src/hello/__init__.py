"""A minimal greeting package."""

__all__ = ["greet"]


def greet(name: str = "World") -> str:
    """Return a greeting for ``name``."""
    return f"Hello, {name}!"
