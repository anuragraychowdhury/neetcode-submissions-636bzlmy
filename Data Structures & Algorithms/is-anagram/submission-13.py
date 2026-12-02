class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        '''
            when the freq dictionaries of the two strings are the same, they are anagrams
            can use a list of 26 0s and use the index to represent the letter -- O(1) space
        '''
        s_map = [0] * 26
        t_map = [0] * 26

        for letter in s:
            s_map[ord(f"{letter}") - ord('a')] += 1
        
        for letter in t:
            t_map[ord(f"{letter}") - ord('a')] += 1
        
        return s_map == t_map
        