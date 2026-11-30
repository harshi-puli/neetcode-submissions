class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS, COLS = len(board), len(board[0])

        def dfs(i, r, c):
            if i == len(word):
                return True
            if not (r in range(ROWS) and c in range(COLS)) or board[r][c] != word[i]:
                return False
            
            tmp = board[r][c]
            board[r][c] = "#"

            found = (
                dfs(i + 1, r + 1, c)
                or dfs(i + 1, r - 1, c)
                or dfs(i + 1, r, c + 1)
                or dfs(i + 1, r, c - 1)
            )

            board[r][c] = tmp
            return found

            
        
        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == word[0]:
                    if dfs(0, r, c):
                        return True
        
        return False


