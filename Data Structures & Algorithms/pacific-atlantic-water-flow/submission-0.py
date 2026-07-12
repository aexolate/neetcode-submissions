class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        if not heights or not heights[0]:
            return []
        
        rows, cols = len(heights), len(heights[0])
        
        # Matrices to track cells that can reach each ocean
        pacific_reachable = [[False] * cols for _ in range(rows)]
        atlantic_reachable = [[False] * cols for _ in range(rows)]
        
        # Directions for moving in 4 directions
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        
        def dfs(r, c, reachable):
            """Perform DFS and mark all reachable cells."""
            reachable[r][c] = True
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                # Continue DFS if:
                # 1. Next cell is within bounds
                # 2. Not visited yet
                # 3. Next cell is equal or higher (ensuring water can flow)
                if 0 <= nr < rows and 0 <= nc < cols and not reachable[nr][nc] and heights[nr][nc] >= heights[r][c]:
                    dfs(nr, nc, reachable)
        
        # Start DFS from Pacific border (left & top edges)
        for c in range(cols):
            dfs(0, c, pacific_reachable)  # Top row
            dfs(rows - 1, c, atlantic_reachable)  # Bottom row
        
        for r in range(rows):
            dfs(r, 0, pacific_reachable)  # Left column
            dfs(r, cols - 1, atlantic_reachable)  # Right column
        
        # Collect the cells that can reach both oceans
        result = [[r, c] for r in range(rows) for c in range(cols) if pacific_reachable[r][c] and atlantic_reachable[r][c]]
        
        return result