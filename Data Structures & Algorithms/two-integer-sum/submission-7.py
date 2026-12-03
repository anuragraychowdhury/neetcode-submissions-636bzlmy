class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        '''
            brute force: go through every combination of sums and check whether it sums to target
            O(n^2)

            optimized with O(n) space -- check if target - number is in map; if it is, you have both parts
            if it is not, store the number and the index. the smaller index will be the one in the map
            since we are moving in order
        '''
        checked = {}
        for i in range(len(nums)):
            if target - nums[i] in checked:
                return [checked[target - nums[i]], i]
            checked[nums[i]] = i
        
            
