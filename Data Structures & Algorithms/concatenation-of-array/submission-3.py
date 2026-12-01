class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        '''
            [0,0,0,0,0,0,0,0]
            size = len(nums)
            loop through nums
            nums[index] = index % size
        '''
        size = len(nums)
        res = [0] * (size * 2)

        for index in range(len(res)):
            res[index] = nums[index % size]
        return res 


