class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        right = left = 1

        while right < len(nums):
            while right < len(nums) and nums[right] == nums[right-1]:
                right += 1
            
            if right == len(nums):
                break
            nums[left] = nums[right]
            left += 1
            right += 1
        return left