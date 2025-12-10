from encrypt import generate_key, encrypt_logs, decrypt_entry
from sse import generate_search_key, build_encrypted_index, generate_trapdoor, search_index
from rbac import User, can_decrypt, determine_enc_key
from storage import store_encrypted_entries, store_index, load_encrypted_entry
from evaluate import evaluate_system
import os
import sys

def main():
    print("[DEBUG] Starting main.py", flush=True)
    print("[DEBUG] Python version:", sys.version, flush=True)
    print("[DEBUG] Current directory:", os.getcwd(), flush=True)
    
    # Setup
    try:
        keys_dict = {'key_admin': generate_key(), 'key_operator': generate_key()}
        search_key = generate_search_key()
        print("[DEBUG] Keys generated", flush=True)
    except Exception as e:
        print(f"[ERROR] Key generation failed: {e}", flush=True)
        return
    
    # Verify input file
    input_file = 'sample_logs.txt'
    print(f"[DEBUG] Checking input file: {input_file}", flush=True)
    if not os.path.exists(input_file):
        print(f"[ERROR] Input file {input_file} not found", flush=True)
        return
    if os.path.getsize(input_file) == 0:
        print(f"[ERROR] Input file {input_file} is empty", flush=True)
        return
    print(f"[DEBUG] Input file {input_file} found, size: {os.path.getsize(input_file)} bytes", flush=True)
    
    # Encrypt and index
    try:
        plaintext_entries, enc_entries = encrypt_logs(input_file, keys_dict, 'encrypted_entries')
        print(f"[DEBUG] Encrypted {len(plaintext_entries)} entries", flush=True)
        if not plaintext_entries:
            print("[ERROR] No entries processed from input file", flush=True)
            return
        enc_key_ids = [key_id for _, key_id in enc_entries]
        index = build_encrypted_index(plaintext_entries, search_key, enc_key_ids)
        print(f"[DEBUG] Index built with {len(index)} keywords", flush=True)
    except Exception as e:
        print(f"[ERROR] Encryption/indexing failed: {e}", flush=True)
        return
    
    # Store
    try:
        stored_entries = store_encrypted_entries(enc_entries, 'encrypted_entries')
        store_index(index, 'index.json')
        print(f"[DEBUG] Stored {len(stored_entries)} entries and index.json", flush=True)
    except Exception as e:
        print(f"[ERROR] Storage failed: {e}", flush=True)
        return
    
    # User input
    try:
        print("[DEBUG] Waiting for user input", flush=True)
        role = input("Enter role (admin/operator): ").strip().lower()
        print(f"[DEBUG] Received role: {role}", flush=True)
        if role not in ['admin', 'operator']:
            print("[ERROR] Invalid role. Use 'admin' or 'operator'", flush=True)
            return
        keyword = input("Enter search keyword: ").strip().lower()
        print(f"[DEBUG] Received keyword: {keyword}", flush=True)
        if not keyword:
            print("[ERROR] Keyword cannot be empty", flush=True)
            return
        user = User(role, keys_dict)

        print(f"[DEBUG] User created: {role}", flush=True)
    except Exception as e:
        print(f"[ERROR] Input handling failed: {e}", flush=True)
        return
    
    # Search and decrypt exact matches
    try:
        trapdoor = generate_trapdoor(keyword, search_key)
        matches = search_index(trapdoor, index)
        print(f"[DEBUG] Found {len(matches)} matches for keyword '{keyword}'", flush=True)
        results = []
        for entry_id, enc_key_id in matches:
            if can_decrypt(user, enc_key_id):
                file_path = f"encrypted_entries/entry_{entry_id}.enc"
                ciphertext = load_encrypted_entry(file_path)
                key = user.keys[enc_key_id]
                plain = decrypt_entry(ciphertext, key)
                if plain and keyword in plain.lower():
                    results.append(plain)
        print("Decrypted exact matches:", results if results else "None", flush=True)
    except Exception as e:
        print(f"[ERROR] Search/decryption failed: {e}", flush=True)
        return
    
    # Evaluate with visualizations
    try:
        evaluate_system(input_file, 'encrypted_entries', 'index.json', keyword, search_key, index, user, keys_dict, plaintext_entries, enc_entries, results)
    except Exception as e:
        print(f"[ERROR] Evaluation failed: {e}", flush=True)

if __name__ == "__main__":
    main()