class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        path = []
        curr_sum = 0

        def backtrack(start):
            nonlocal curr_sum
            if curr_sum > target:
                return
            if curr_sum == target:
                res.append(path.copy())
                return
            
            for i in range(start, len(nums)):
                curr_sum += nums[i]
                path.append(nums[i])
                backtrack(i)
                path.pop()
                curr_sum -= nums[i]
            return
        backtrack(0)
        return res