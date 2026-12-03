class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        '''
            go through each word in strs, put the letters in a fixed list: [0] * 26
            check if the tuple(key) is in the dict, if so, append to the list of words with that key
            otherwise, just put it in 
        '''
        anagrams = defaultdict(list)
        for word in strs:
            key = [0] * 26
            for i in range(len(word)):
                key[ord(f"{word[i]}") - ord('a')] += 1
            
            anagrams[tuple(key)].append(word)
        
        res = []
        for lst in anagrams.values():
            res.append(lst)
        return res