class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        columns = len(grid[0])
        perimeter = 0
        directions = [
            (-1, 0),
            (1, 0),
            (0, -1),
            (0, 1)
        ]

        for r in range(rows):
            for c in range(columns):
                if grid[r][c] == 1:

                    for dr, dc in directions:
                        nr = r + dr
                        nc = c + dc

                        if 0 <= nr < rows and 0 <= nc < columns:
                            if grid[nr][nc] == 0:
                                perimeter += 1
                        else:
                            perimeter += 1

        return perimeter
