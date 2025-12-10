#!/usr/bin/env python3

print("Testing imports...")

try:
    from Crypto.Cipher import AES
    from Crypto.Util.Padding import pad, unpad
    from Crypto.Random import get_random_bytes
    from Crypto.Hash import HMAC, SHA256
    print("[OK] pycryptodome imports successful")
except ImportError as e:
    print(f"[ERROR] pycryptodome import failed: {e}")
    print("Install with: pip install pycryptodome")

try:
    import os, sys, re, json
    print("[OK] Standard library imports successful")
except ImportError as e:
    print(f"[ERROR] Standard library import failed: {e}")

try:
    from encrypt import generate_key
    from sse import generate_search_key
    from rbac import User
    from storage import store_encrypted_entries
    from evaluate import evaluate_system
    print("[OK] Local module imports successful")
except ImportError as e:
    print(f"[ERROR] Local module import failed: {e}")

print("Import test complete.")