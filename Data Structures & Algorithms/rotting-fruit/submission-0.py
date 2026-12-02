class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        EMPTY = 0
        FRESH = 1
        ROTTEN = 2

        rows = len(grid)
        cols = len(grid[0])

        minutes = 0

        while True:
            to_rot = []

            for i in range(rows):
                for j in range(cols):
                    if grid[i][j] == ROTTEN:
                        if grid[min(i + 1, rows - 1)][j] == FRESH:
                            to_rot.append((min(i + 1, rows - 1), j))
                        if grid[max(i - 1, 0)][j] == FRESH:
                            to_rot.append((max(i - 1, 0), j))
                        if grid[i][max(j - 1, 0)] == FRESH:
                            to_rot.append((i, max(j - 1, 0)))
                        if grid[i][min(j + 1, cols - 1)] == FRESH:
                            to_rot.append((i, min(j + 1, cols - 1)))

            if not to_rot:
                break

            for i, j in to_rot:
                grid[i][j] = ROTTEN
            minutes += 1

        for row in grid:
            if FRESH in row:
                return -1

        return minutes