class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = {i: [] for i in range(n)}

        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)
        
        ans = 0
        visited = set()

        def dfs(node, parent):
            nonlocal ans
            if node not in visited:
                ans += 1
            
            visited.add(node)

            for neighbor in adj[node]:
                if neighbor == parent or neighbor in visited:
                    continue
                visited.add(neighbor)
                dfs(neighbor, node)
        
        for i in range(n):
            dfs(i, -1)
        
        return ans