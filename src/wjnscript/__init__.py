"""Short messages between AI agents, short views of long logs."""
from .codec import ROLES, decode, encode, general

__version__ = "0.6.0"
__all__ = ["ROLES", "decode", "encode", "general", "__version__"]
