from Crypto.Hash import HMAC, SHA256
import re
from Crypto.Random import get_random_bytes

def generate_search_key():
    return get_random_bytes(32)

def extract_keywords(text):
    words = re.findall(r'\w+', text.lower())
    return set(words)

def build_encrypted_index(entries, search_key, enc_key_ids):
    index = {}
    for entry_id, entry in enumerate(entries):
        keywords = extract_keywords(entry)
        enc_key_id = enc_key_ids[entry_id]
        for kw in keywords:
            hmac = HMAC.new(search_key, digestmod=SHA256)
            hmac.update(kw.encode('utf-8'))
            enc_kw = hmac.digest()
            if enc_kw not in index:
                index[enc_kw] = []
            index[enc_kw].append((entry_id, enc_key_id))
    return index

def generate_trapdoor(query_kw, search_key):
    hmac = HMAC.new(search_key, digestmod=SHA256)
    hmac.update(query_kw.lower().encode('utf-8'))
    return hmac.digest()

def search_index(trapdoor, index):
    return index.get(trapdoor, [])