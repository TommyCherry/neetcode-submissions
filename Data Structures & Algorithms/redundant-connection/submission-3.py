class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        parent = [i for i in range(len(edges) + 1)]
        
        def find(x):

            while x != parent[x]:
                x = parent[x]
            
            return x
        
        def union(a, b):
            root_a = find(a)
            root_b = find(b)

            if root_a == root_b:
                return False

            parent[root_b] = root_a
            return True


        for a, b in edges:
            if find(a) == find(b):
                return [a, b]
            
            union(a, b)