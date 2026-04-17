"""
phoenixrootfuzz package

Expose a simple API so other PhoenixRoot modules can import:
from phoenixrootfuzz import main, Fuzzer
"""
__version__ = "Mark X"

from .cli import main  # convenience: allow python -m phoenixrootfuzz to call main
from .fuzzer import Fuzzer, load_wordlist

__all__ = ["main", "Fuzzer", "load_wordlist", "__version__"]
