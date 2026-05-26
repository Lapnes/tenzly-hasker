"""
Command-line interface for Tenzly-Hasker.
"""

import argparse
import sys

from .cracker import crack_with_wordlist, verify_hash


def main():
    parser = argparse.ArgumentParser(
        prog='tenzly-hasker',
        description='Tenzly password hash cracker with wordlist support',
        epilog='Example: tenzly-hasker -H 5f4dcc3b5aa765d61d8327deb882cf99 -w /usr/share/dict/words',
        formatter_class=argparse.RawDescriptionHelpFormatter
    )

    parser.add_argument(
        '-H', '--hash',
        required=True,
        help='Target hash to crack (hex format)'
    )

    parser.add_argument(
        '-w', '--wordlist',
        default='/usr/share/dict/words',
        help='Path to wordlist file (default: /usr/share/dict/words)'
    )

    parser.add_argument(
        '-a', '--algorithm',
        choices=['md5', 'sha1', 'sha256', 'sha512'],
        default='md5',
        help='Hash algorithm (default: md5)'
    )

    parser.add_argument(
        '-v', '--verbose',
        action='store_true',
        help='Show progress every 100k attempts'
    )

    parser.add_argument(
        '--verify',
        metavar='PASSWORD',
        help='Verify if PASSWORD produces the target hash'
    )

    parser.add_argument(
        '-V', '--version',
        action='version',
        version='%(prog)s 1.0.0'
    )

    args = parser.parse_args()

    # Verify mode
    if args.verify:
        match = verify_hash(args.hash, args.verify, args.algorithm)
        print(f"[*] Verification: {'MATCH' if match else 'NO MATCH'}")
        sys.exit(0 if match else 1)

    # Crack mode
    result = crack_with_wordlist(
        target_hash=args.hash,
        wordlist_path=args.wordlist,
        algorithm=args.algorithm,
        verbose=args.verbose
    )

    sys.exit(0 if result else 1)


if __name__ == '__main__':
    main()
