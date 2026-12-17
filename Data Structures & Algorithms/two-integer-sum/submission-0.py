class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        res = []
        for i in range(len(nums)):
            to_find = target - nums[i]
            if to_find in seen:
                res = [seen[to_find], i]
            seen[nums[i]] = i
        return res