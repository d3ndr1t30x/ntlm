#!/usr/bin/env python3
import hashlib
import argparse

def ntlm_hash(password: str) -> str:
    """Generate an NTLM hash from a plaintext password."""
    pw_bytes = password.encode('utf-16le')
    md4_hash = hashlib.new('md4', pw_bytes).digest()
    return md4_hash.hex().upper()

def main():
    parser = argparse.ArgumentParser(
        description="Generate NTLM hash from a plaintext password."
    )
    parser.add_argument(
        "password",
        help="The plaintext password to convert into an NTLM hash."
    )
    args = parser.parse_args()
    print(ntlm_hash(args.password))

if __name__ == "__main__":
    main()
