class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        seen = {}
        maj = len(nums) // 2

        for i in range(len(nums)):
            seen[nums[i]] = seen.get(nums[i], 0) + 1
            if seen[nums[i]] > maj:
                return nums[i]