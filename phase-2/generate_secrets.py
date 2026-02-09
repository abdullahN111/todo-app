#!/usr/bin/env python3
"""
Utility script to generate secure secrets for the Todo application.
"""

import secrets
import string
import argparse


def generate_secret(length=32):
    """Generate a secure random secret string."""
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*-_=+"
    return ''.join(secrets.choice(alphabet) for _ in range(length))


def main():
    parser = argparse.ArgumentParser(description='Generate secure secrets for Todo application')
    parser.add_argument('--length', type=int, default=32, help='Length of the secret (default: 32)')
    parser.add_argument('--count', type=int, default=1, help='Number of secrets to generate (default: 1)')

    args = parser.parse_args()

    print("Generated secure secrets:")
    print("-" * 50)

    for i in range(args.count):
        secret = generate_secret(args.length)
        print(f"Secret {i+1}: {secret}")

    print("-" * 50)
    print("\nExample .env file entries:")
    print(f"BETTER_AUTH_SECRET={generate_secret(32)}")
    print(f"JWT_SECRET={generate_secret(32)}")


if __name__ == "__main__":
    main()