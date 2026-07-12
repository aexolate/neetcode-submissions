class Solution:
    from typing import List

class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        if not heights or not heights[0]:
            return []
        
        rows, cols = len(heights), len(heights[0])
        
        # Sets to track cells that can reach each ocean
        pacific = set()
        atlantic = set()
        
        # Directions for moving in 4 directions (up, down, left, right)
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        
        def dfs(r, c, reachable):
            """Perform DFS and mark all reachable cells."""
            reachable.add((r, c))  # Mark cell as visited
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                # Continue DFS if:
                # 1. Next cell is within bounds
                # 2. Not visited yet
                # 3. Next cell is equal or higher (ensuring water can flow)
                if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in reachable and heights[nr][nc] >= heights[r][c]:
                    dfs(nr, nc, reachable)
        
        # Start DFS from Pacific border (top row & left column)
        for c in range(cols):
            dfs(0, c, pacific)  # Top row (Pacific)
            dfs(rows - 1, c, atlantic)  # Bottom row (Atlantic)
        
        for r in range(rows):
            dfs(r, 0, pacific)  # Left column (Pacific)
            dfs(r, cols - 1, atlantic)  # Right column (Atlantic)
        
        # Collect the cells that can reach both oceans
        return list(pacific & atlantic)  # Intersection of both sets
