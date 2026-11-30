class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        if not grid:
            return 0

        ROWS, COLS = len(grid), len(grid[0])
        fresh = 0
        rotten = deque()
        dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    rotten.append((r,c))
                elif grid[r][c] == 1:
                    fresh += 1
        
        minutes = 0

        while rotten and fresh:
            for _ in range(len(rotten)):
                cr, cc = rotten.popleft()

                for dr, dc in dirs:
                    nr, nc = cr + dr, cc + dc

                    if nr in range(ROWS) and nc in range(COLS) and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        fresh -= 1
                        rotten.append((nr, nc))

            minutes += 1
        
        if fresh:
            return -1

        return minutes


            

