class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        res = 0
        curr_xor = 0

        def backtrack(start):
            nonlocal res
            nonlocal curr_xor
            res += curr_xor
            for i in range(start, len(nums)):
                curr_xor ^= nums[i]
                backtrack(i+1)
                curr_xor ^= nums[i]                
        backtrack(0)
        return res