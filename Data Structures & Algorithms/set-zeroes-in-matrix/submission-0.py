class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        if not matrix:
            return None

        ROWS, COLS = len(matrix), len(matrix[0])
        zeros = deque([])

        for r in range(ROWS):
            for c in range(COLS):
                if matrix[r][c] == 0:
                    zeros.append((r,c))
        
        def dfs(r,c):
            matrix[cr] = [0] * COLS

            for i in range(ROWS):
                matrix[i][c] = 0
        
        while zeros:
            curr = zeros.popleft()
            cr, cc = curr[0], curr[1]
            dfs(cr, cc)
            
