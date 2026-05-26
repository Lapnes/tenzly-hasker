"""
Core hash cracking engine for Tenzly-Hasker.
"""

import hashlib
import sys
import time
from pathlib import Path


SUPPORTED_ALGORITHMS = {
    'md5': hashlib.md5,
    'sha1': hashlib.sha1,
    'sha256': hashlib.sha256,
    'sha512': hashlib.sha512,
}


def crack_with_wordlist(target_hash, wordlist_path, algorithm='md5', verbose=False):
    """Crack hash using wordlist dictionary attack."""
    hasher = SUPPORTED_ALGORITHMS.get(algorithm.lower())
    if not hasher:
        print(f"[!] Unsupported algorithm: {algorithm}")
        return None

    wordlist = Path(wordlist_path)
    if not wordlist.exists():
        print(f"[!] Wordlist not found: {wordlist_path}")
        return None

    start_time = time.time()
    attempts = 0

    print(f"[*] Starting {algorithm.upper()} crack...")
    print(f"[*] Target: {target_hash}")
    print(f"[*] Wordlist: {wordlist_path}")
    print(f"[*] This may take a while...\n")

    try:
        with open(wordlist, 'r', encoding='utf-8', errors='ignore') as f:
            for line in f:
                word = line.strip()
                if not word:
                    continue

                attempts += 1
                hashed = hasher(word.encode()).hexdigest()

                if verbose and attempts % 100000 == 0:
                    elapsed = time.time() - start_time
                    print(f"[*] Attempts: {attempts} | Speed: {attempts/elapsed:.0f} words/sec")

                if hashed == target_hash.lower():
                    elapsed = time.time() - start_time
                    print(f"\n[+] CRACKED in {elapsed:.2f}s after {attempts} attempts!")
                    print(f"[+] Password: {word}")
                    return word

    except KeyboardInterrupt:
        print("\n[!] Cracking interrupted by user")
        return None

    elapsed = time.time() - start_time
    print(f"\n[-] Failed after {attempts} attempts ({elapsed:.2f}s)")
    return None


def verify_hash(target_hash, password, algorithm='md5'):
    """Verify if password matches target hash."""
    hasher = SUPPORTED_ALGORITHMS.get(algorithm.lower())
    if not hasher:
        return False
    return hasher(password.encode()).hexdigest() == target_hash.lower()
