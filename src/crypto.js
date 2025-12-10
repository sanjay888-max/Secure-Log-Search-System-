import CryptoJS from 'crypto-js';

export const generateKey = () => {
  return CryptoJS.lib.WordArray.random(256/8).toString();
};

export const encryptEntry = (plaintext, key) => {
  const encrypted = CryptoJS.AES.encrypt(plaintext, key).toString();
  return encrypted;
};

export const decryptEntry = (ciphertext, key) => {
  try {
    const bytes = CryptoJS.AES.decrypt(ciphertext, key);
    return bytes.toString(CryptoJS.enc.Utf8);
  } catch (error) {
    return null;
  }
};

export const generateSearchKey = () => {
  return CryptoJS.lib.WordArray.random(256/8).toString();
};

export const generateTrapdoor = (keyword, searchKey) => {
  return CryptoJS.HmacSHA256(keyword.toLowerCase(), searchKey).toString();
};