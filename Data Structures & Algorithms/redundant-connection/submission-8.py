class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)
        parent = list(range(n + 1))
        size = [1] * (n + 1)

        def find(x):
            if x == parent[x]:
                return x
            
            parent[x] = find(parent[x])
            return parent[x]

        def union(a, b):
            root1 = find(a)
            root2 = find(b)

            if root1 == root2:
                return False
                
            if size[root1] > size[root2]:
                root1, root2 = root2, root1
            
            parent[root1] = parent[root2]
            size[root2] += size[root1]
            return True

        for a, b in edges:
            if not union(a, b):
                return [a, b]