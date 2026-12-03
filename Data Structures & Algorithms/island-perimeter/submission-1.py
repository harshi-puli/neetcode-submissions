class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        if not grid:
            return 0

        ROWS, COLS = len(grid), len(grid[0])
        dirs = [(1,0), (-1, 0), (0, 1), (0, -1)]
        visited = set()
        perimeter = 0

        def bfs(r, c):
            if (r,c) in visited:
                return 0
            
            visited.add((r, c))
            q = deque([])
            q.append((r,c))
            surrounding = 0

            while q:
                cr, cc = q.popleft()

                for dr, dc in dirs:
                    nr, nc = cr + dr, cc + dc

                    if nr in range(ROWS) and nc in range(COLS) and grid[nr][nc] == 1:
                        if (nr,nc) not in visited:
                            q.append((nr, nc))
                            visited.add((nr, nc))
                    else:
                        surrounding += 1
                        
            return surrounding
                        
        
    
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    perimeter += bfs(r, c)
        
        return perimeter

        
