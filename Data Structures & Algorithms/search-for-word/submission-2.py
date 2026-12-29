class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])

        def dfs(r, c, w, v):
            if not w:
                return True
            if r < 0 or r >= rows or c < 0 or c >= cols or (r, c) in v or board[r][c] != w[0]:
                return False
            v.add((r, c))
            found = (dfs(r + 1, c, w[1:], v) or dfs(r - 1, c, w[1:], v) or dfs(r, c + 1, w[1:], v) or dfs(r, c - 1, w[1:], v))
            v.remove((r, c))
            return found

        for i in range(rows):
            for j in range(cols):
                if dfs(i, j, word, set()):
                    return True
        
        return False
                    


                    