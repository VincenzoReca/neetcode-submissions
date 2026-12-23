class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited = set()
        res = 0
        directions = [
            (1, 0),
            (-1, 0),
            (0, 1),
            (0, -1)
        ]
        rows = len(grid)
        columns = len(grid[0])

        def dfs(position):
            visited.add(position)
            for dc, dr in directions:
                nc = position[1] + dc
                nr = position[0] + dr
                
                if 0 <= nr < rows and 0 <= nc < columns:
                    if grid[nr][nc] == "0" or (nr,nc) in visited:
                        continue
                    else:
                        dfs((nr, nc))
        
        for r in range(rows):
            for c in range(columns):
                if (r,c) not in visited and grid[r][c] == "1":
                    res += 1
                    dfs((r,c))
        return res