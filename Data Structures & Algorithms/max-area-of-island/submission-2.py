class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        maxArea = 0

        def getArea(i, j):
            if i < 0 or i >= rows or j < 0 or j >= cols or grid[i][j] == 0:
                return 0
            grid[i][j] = 0
            return 1 + getArea(i + 1, j) + getArea(i - 1, j) + getArea(i, j + 1) + getArea(i, j - 1)

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 0:
                    continue
                area = getArea(i, j)
                maxArea = max(area, maxArea)

        return maxArea