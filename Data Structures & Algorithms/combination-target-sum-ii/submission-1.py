class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        curr_sum = 0
        res = []
        path = []
        candidates.sort()

        def backtrack(start, curr_sum):
            if curr_sum > target:
                return
            if curr_sum == target:
                res.append(path.copy())
                return

            for i in range(start, len(candidates)):
                if i > start and candidates[i] == candidates[i-1]:
                    continue
                path.append(candidates[i])
                curr_sum += candidates[i]
                backtrack(i+1, curr_sum)
                curr_sum -= candidates[i]
                path.pop()
        backtrack(0, curr_sum)
        return res