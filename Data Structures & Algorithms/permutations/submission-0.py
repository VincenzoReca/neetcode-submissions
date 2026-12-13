class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        path = []
        length = len(nums)
        seen = set()

        def backtrack():
            nonlocal seen

            if len(path) == length:
                res.append(path.copy())
                return

            for i in range(length):
                if nums[i] in seen:
                    continue
                path.append(nums[i])
                seen.add(nums[i])
                backtrack()
                path.pop()
                seen.remove(nums[i])
        backtrack()
        return res