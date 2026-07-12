class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
    
        ROWS = len(grid)
        COLS = len(grid[0])
        DIRS = [[0,1],[1,0],[-1,0],[0,-1]]
        max_area = 0

        def bfs(i, j):
            area = 1
            q = deque()
            q.append((i,j))
            grid[i][j] = "0"

            while q:
                i, j = q.popleft()
                for dr, dc in DIRS:
                    nr, nc = i + dr, j + dc

                    if nr >= 0 and nr < ROWS and nc >= 0 and nc < COLS\
                    and grid[nr][nc] == 1:
                        q.append((nr, nc))
                        grid[nr][nc] = 0
                        area += 1
            
            return area

        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 1:
                    max_area = max(max_area, bfs(i, j))

        return max_area