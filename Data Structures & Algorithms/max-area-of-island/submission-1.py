class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        curr_max = 0
        res = 0
        seen = set()
        dir = [
            (1,0),
            (-1,0),
            (0,1),
            (0,-1)
        ]
        rows = len(grid)
        columns = len(grid[0])

        def dfs(position):
            nonlocal curr_max
            seen.add((position[0],position[1]))
            curr_max += 1

            for dr, dc in dir:
                nr = position[0] +dr
                nc = position[1] +dc
                if 0 <= nr < rows and 0 <= nc < columns:
                    if (nr, nc) not in seen and grid[nr][nc] == 1:
                        dfs((nr, nc))
                    else:
                        continue

        for r in range(rows):
            for c in range(columns):
                if (r,c) not in seen and grid[r][c] == 1:
                    curr_max = 0
                    dfs((r,c))
                    res = max(res, curr_max)
        return res
                