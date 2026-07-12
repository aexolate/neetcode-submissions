class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        def bfs(i, j):
            dirs = [[1,0], [0,1], [-1,0], [0, -1]]

            q = deque()
            q.append((i, j))
            grid[i][j] = "0"

            while q:
                r, c = q.popleft()
                for dr, dc in dirs:
                    nr, nc = r + dr, c + dc

                    if nr < 0 or nr >= len(grid) \
                    or nc < 0 or nc >= len(grid[0]) \
                    or grid[nr][nc] == "0":
                        continue

                    q.append((nr, nc))
                    grid[nr][nc] = "0"


        islands = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == "1":
                    bfs(i, j)
                    islands += 1

        return islands