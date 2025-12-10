import os
import json
import base64

def store_encrypted_entries(entries, output_dir):
    """
    Store encrypted entries as files in output_dir.
    Args:
        entries: List of (ciphertext, enc_key_id) tuples.
        output_dir: Directory to save encrypted files.
    Returns:
        List of file paths.
    """
    os.makedirs(output_dir, exist_ok=True)
    file_paths = []
    for idx, (ciphertext, enc_key_id) in enumerate(entries):
        file_path = f"{output_dir}/entry_{idx}.enc"
        with open(file_path, 'wb') as f:
            f.write(ciphertext)
        file_paths.append((file_path, enc_key_id))
    return file_paths

def store_index(index, output_file):
    """
    Store SSE index as JSON with base64-encoded trapdoors.
    Args:
        index: Dict mapping trapdoor (bytes) to list of (entry_id, enc_key_id).
        output_file: Path to save JSON.
    """
    serialized_index = {}
    for trapdoor, entries in index.items():
        # Convert trapdoor bytes to base64 string
        trapdoor_b64 = base64.b64encode(trapdoor).decode('utf-8')
        serialized_index[trapdoor_b64] = entries  # List of (entry_id, enc_key_id)
    
    with open(output_file, 'w') as f:
        json.dump(serialized_index, f)

def load_index(input_file):
    """
    Load SSE index from JSON.
    Returns:
        Dict mapping trapdoor (bytes) to list of (entry_id, enc_key_id).
    """
    with open(input_file, 'r') as f:
        serialized_index = json.load(f)
    
    index = {}
    for trapdoor_b64, entries in serialized_index.items():
        trapdoor = base64.b64decode(trapdoor_b64)
        index[trapdoor] = entries
    return index

def load_encrypted_entry(file_path):
    """
    Load encrypted entry from file.
    Returns:
        Ciphertext bytes.
    """
    with open(file_path, 'rb') as f:
        return f.read()