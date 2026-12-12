class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        path = []
        length = len(nums)
        cum_sum = 0
        curr_xor = 0

        def backtrack(start):
            nonlocal cum_sum
            nonlocal curr_xor
            for j in path:
                curr_xor ^= j
            cum_sum += curr_xor
            curr_xor = 0
            for i in range(start, len(nums)):
                path.append(nums[i])
                backtrack(i+1)
                path.pop()
        backtrack(0)
        return cum_sum