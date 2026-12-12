class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        path = []
        length = len(nums)
        cum_sum = 0
        curr_xor = 0

        def backtrack(start):
            nonlocal cum_sum
            nonlocal curr_xor
            cum_sum += curr_xor
            for i in range(start, len(nums)):
                curr_xor ^= nums[i]
                backtrack(i+1)
                curr_xor ^= nums[i]                
        backtrack(0)
        return cum_sum