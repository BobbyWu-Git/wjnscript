"""Shorten long work logs before an AI reads them."""
from .codec import ROLES, decode, encode, general

__version__ = "0.5.0"
__all__ = ["ROLES", "decode", "encode", "general", "__version__"]
