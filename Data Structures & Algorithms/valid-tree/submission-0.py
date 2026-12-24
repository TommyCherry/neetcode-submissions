class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        adj = {i: [] for i in range(n)}
        
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)
        
        visited = set()

        def dfs(node, parent):
            if node in visited:
                return False
            
            visited.add(node)
            
            for neighbor in adj[node]:
                # TODO 1: Skip the neighbor if it's the parent
                if neighbor == parent:
                    continue
                # TODO 2: Recursively explore the neighbor
                if not dfs(neighbor, node):
                    return False
                # and propagate False if a cycle is detected
            return True

        
        return dfs(0, -1) and len(visited) == n

        