class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        '''
            brute force: go through every combination of sums and check whether it sums to target
            O(n^2)
        '''
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i,j]
            
