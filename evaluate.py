import timeit
import os
import base64
from encrypt import decrypt_entry
from sse import generate_trapdoor, search_index
from rbac import User, can_decrypt
from storage import load_encrypted_entry
from visualize import create_visualizations, create_search_visualization


def measure_search_time(keyword, search_key, index):
    """Measure time to generate trapdoor and search index."""
    setup = f"""
from sse import generate_trapdoor, search_index
keyword = '{keyword}'
search_key = {search_key!r}
index = {index!r}
"""
    code = "generate_trapdoor(keyword, search_key); search_index(generate_trapdoor(keyword, search_key), index)"
    return timeit.timeit(code, setup=setup, number=1000) / 1000 * 1000  # ms

def measure_decryption_time(ciphertext, key):
    """Measure time to decrypt one entry."""
    setup = f"""
from encrypt import decrypt_entry
ciphertext = {ciphertext!r}
key = {key!r}
"""
    code = "decrypt_entry(ciphertext, key)"
    return timeit.timeit(code, setup=setup, number=1000) / 1000 * 1000  # ms

def calculate_storage_overhead(plaintext_file, encrypted_dir):
    """Calculate plaintext vs. encrypted storage size."""
    plaintext_size = os.path.getsize(plaintext_file)
    encrypted_size = sum(os.path.getsize(os.path.join(encrypted_dir, f)) 
                        for f in os.listdir(encrypted_dir) if f.endswith('.enc'))
    return plaintext_size, encrypted_size

def evaluate_system(plaintext_file, encrypted_dir, index_file, keyword, search_key, index, user, keys_dict, plaintext_entries=None, enc_entries=None, search_results=None):
    """
    Evaluate efficiency, storage, and create visualizations.
    """
    # Efficiency
    search_time = measure_search_time(keyword, search_key, index)
    sample_ciphertext = load_encrypted_entry(f"{encrypted_dir}/entry_0.enc")
    decryption_time = measure_decryption_time(sample_ciphertext, keys_dict['key_admin'])
    
    # Storage
    plaintext_size, encrypted_size = calculate_storage_overhead(plaintext_file, encrypted_dir)
    index_size = os.path.getsize(index_file) if os.path.exists(index_file) else 0
    
    # Count entries by access level
    admin_count = sum(1 for _, key_id in enc_entries if key_id == 'key_admin') if enc_entries else 0
    operator_count = sum(1 for _, key_id in enc_entries if key_id == 'key_operator') if enc_entries else 0
    total_entries = len(plaintext_entries) if plaintext_entries else 0
    
    # Output
    print("=== Evaluation Metrics ===")
    print(f"[INFO] Search time: {search_time:.2f} ms")
    print(f"[INFO] Decryption time (per entry): {decryption_time:.2f} ms")
    print(f"[INFO] Storage overhead: {plaintext_size} bytes plaintext -> {encrypted_size} bytes encrypted")
    print(f"[INFO] Index size: {index_size / 1024:.2f} KB")
    print(f"[INFO] Total entries processed: {total_entries}")
    print(f"[INFO] Admin-level entries: {admin_count}")
    print(f"[INFO] Operator-level entries: {operator_count}")
    
    # Create visualizations
    if plaintext_entries and enc_entries:
        try:
            metrics_data = {
                'plaintext_size': plaintext_size,
                'encrypted_size': encrypted_size,
                'index_size': index_size,
                'search_time': search_time,
                'decryption_time': decryption_time
            }
            
            print("\n[INFO] Creating comprehensive visualizations...")
            create_visualizations(plaintext_entries, enc_entries, index, metrics_data)
            
            if search_results is not None:
                print(f"[INFO] Creating search visualization for '{keyword}'...")
                create_search_visualization(keyword, search_results, search_time, user.role)
                
        except Exception as e:
            print(f"[WARNING] Visualization failed: {e}")
    
    # Manual Security Checks
    print("\n=== Manual Security Checks ===")
    print("[INSTRUCT] Verify encryption:")
    print(f"  - Open {encrypted_dir}/entry_0.enc in a hex editor (e.g., xxd). Confirm random bytes.")
    print("[INSTRUCT] Verify search privacy:")
    print(f"  - Modify main.py to use wrong_search_key. Search '{keyword}' -> Expect [].")
    print("[INSTRUCT] Verify RBAC:")
    print(f"  - Run as operator for '{keyword}' -> Confirm limited results.")
    print(f"  - Run as admin -> Confirm full access.")