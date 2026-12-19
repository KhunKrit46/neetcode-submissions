class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        row = 0
        for r in range(len(matrix)):
            if target >= matrix[r][0]:
                row = r
            else:
                break
        for col in matrix[row]:
            if col == target:
                return True
        return False