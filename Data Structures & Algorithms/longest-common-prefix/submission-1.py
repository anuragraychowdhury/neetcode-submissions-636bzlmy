class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if len(strs) == 0:
            return ''
        if len(strs) == 1:
            return strs[0]
        
        longest_common = float('inf')
        res = ''

        for i in range(len(strs) - 1):
            first_word = strs[i]
            second_word = strs[i + 1]

            j = 0
            curr_str = ''
            
            while (j < len(first_word) and j < len(second_word)) and (first_word[j] == second_word[j]): 
                curr_str += first_word[j]
                j += 1
            
            if curr_str == '':
                return ''
            
            if len(curr_str) < longest_common:
                longest_common = len(curr_str)
                res = curr_str
        return res                