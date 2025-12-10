ROLES = {
    'admin': ['key_admin', 'key_operator'],
    'operator': ['key_operator']
}

class User:
    def __init__(self, role, keys_dict):

        self.role = role
        self.keys = {k: keys_dict[k] for k in ROLES.get(role, [])}

def determine_enc_key(entry):
    sensitive = ['error', 'failure', 'alert']
    return 'key_admin' if any(word in entry.lower() for word in sensitive) else 'key_operator'

def can_decrypt(user, enc_key_id):
    return enc_key_id in user.keys