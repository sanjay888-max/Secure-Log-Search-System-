const ROLES = {
  'admin': ['key_admin', 'key_operator'],
  'operator': ['key_operator']
};

export class User {
  constructor(role, keysDict) {
    this.role = role;
    this.keys = {};
    const allowedKeys = ROLES[role] || [];
    allowedKeys.forEach(keyId => {
      if (keysDict[keyId]) {
        this.keys[keyId] = keysDict[keyId];
      }
    });
  }
}

export const determineEncKey = (entry) => {
  const sensitive = ['error', 'failure', 'alert'];
  return sensitive.some(word => entry.toLowerCase().includes(word)) 
    ? 'key_admin' 
    : 'key_operator';
};

export const canDecrypt = (user, encKeyId) => {
  return encKeyId in user.keys;
};