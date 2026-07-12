"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        
        visited = {}
        queue = deque([node])
        visited[node] = Node(node.val)  # Create the copy of the starting node
        
        while queue:
            current = queue.popleft()
            
            for neighbor in current.neighbors:
                if neighbor not in visited:
                    # Create a copy of the neighbor and add it to the visited map
                    visited[neighbor] = Node(neighbor.val)
                    queue.append(neighbor)
                
                # Add the copied neighbor to the current node's neighbor list
                visited[current].neighbors.append(visited[neighbor])
        
        return visited[node]

