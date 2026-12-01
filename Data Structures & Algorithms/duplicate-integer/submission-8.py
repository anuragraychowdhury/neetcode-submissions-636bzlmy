class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        '''
        set = ()
        if number is in set, return false, otherwise, add it to set
        '''
        checked = set()
        for number in nums:
            if number in checked:
                return True
            checked.add(number)
        return False