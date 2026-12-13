class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        res = []
        path = []
        length = len(nums)
        nums.sort()
        seen = set()

        def backtrack():
            nonlocal seen

            if len(path) == length:
                res.append(path.copy())
                return
            
            for i in range(length):
                if i>0 and nums[i] == nums[i-1] and i-1 not in seen or i in seen:
                    continue
                seen.add(i)
                path.append(nums[i])
                backtrack()
                seen.remove(i)
                path.pop()
        backtrack()
        return res