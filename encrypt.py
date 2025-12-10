from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes
import os
from rbac import determine_enc_key

def generate_key():
    return get_random_bytes(32)

def encrypt_entry(plaintext, key):
    iv = get_random_bytes(AES.block_size)
    cipher = AES.new(key, AES.MODE_CBC, iv)
    padded = pad(plaintext.encode('utf-8'), AES.block_size)
    ciphertext = iv + cipher.encrypt(padded)
    return ciphertext

def decrypt_entry(ciphertext, key):
    iv = ciphertext[:AES.block_size]
    cipher = AES.new(key, AES.MODE_CBC, iv)
    padded = cipher.decrypt(ciphertext[AES.block_size:])
    try:
        return unpad(padded, AES.block_size).decode('utf-8')
    except ValueError:
        return None

def encrypt_logs(log_file, keys_dict, output_dir):
    print(f"[DEBUG] Reading log file: {log_file}")
    with open(log_file, 'r') as f:
        entries = [line.strip() for line in f.readlines() if line.strip()]
    
    print(f"[DEBUG] Found {len(entries)} entries")
    enc_entries = []
    for entry in entries:
        enc_key_id = determine_enc_key(entry)
        enc_entry = encrypt_entry(entry, keys_dict[enc_key_id])
        enc_entries.append((enc_entry, enc_key_id))  # Return ciphertext and key ID
    
    return entries, enc_entries