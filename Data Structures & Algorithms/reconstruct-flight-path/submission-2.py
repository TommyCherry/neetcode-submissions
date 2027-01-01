class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        adj = {}

        for u, v in tickets:
            if u not in adj:
                adj[u] = []
            adj[u].append(v)
        
        for destination in adj.values():
            destination.sort(reverse = True)
        
        ans = []

        def dfs(node):
            while adj.get(node):
                next_node = adj[node].pop()
                dfs(next_node)
            
            ans.append(node)
        
        dfs("JFK")
        
        return ans[::-1]