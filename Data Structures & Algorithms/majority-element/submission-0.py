class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        seen = {}
        length = len(nums)
        maj = length // 2

        for i in range(length):
            seen[nums[i]] = seen.get(nums[i], 0) + 1
            if seen[nums[i]] > maj:
                return nums[i]