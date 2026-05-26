"""
Tenzly-Hasker - Password hash cracker package.

Supports MD5, SHA1, SHA256, SHA512 wordlist attacks.
"""

__version__ = "1.0.0"
__author__ = "Tenzly"

from .cracker import crack_with_wordlist, verify_hash, SUPPORTED_ALGORITHMS

__all__ = ["crack_with_wordlist", "verify_hash", "SUPPORTED_ALGORITHMS"]
