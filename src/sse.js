import { generateTrapdoor } from './crypto';

export const extractKeywords = (text) => {
  const words = text.toLowerCase().match(/\w+/g) || [];
  return [...new Set(words)];
};

export const buildEncryptedIndex = (entries, searchKey, encKeyIds) => {
  const index = {};
  
  entries.forEach((entry, entryId) => {
    const keywords = extractKeywords(entry);
    const encKeyId = encKeyIds[entryId];
    
    keywords.forEach(keyword => {
      const trapdoor = generateTrapdoor(keyword, searchKey);
      if (!index[trapdoor]) {
        index[trapdoor] = [];
      }
      index[trapdoor].push({ entryId, encKeyId });
    });
  });
  
  return index;
};

export const searchIndex = (trapdoor, index) => {
  return index[trapdoor] || [];
};