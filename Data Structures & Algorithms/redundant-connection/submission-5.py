class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        parent = [i for i in range(len(edges) + 1)]
        size = [1] * (len(edges) + 1)
        
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            
            return parent[x]
        
        def union(a, b):
            root_a = find(a)
            root_b = find(b)

            if root_a == root_b:
                return False

            # TODO: Compare component sizes
            if size[root_a] < size[root_b]:
                root_a, root_b = root_b, root_a
            # TODO: Attach smaller root to larger root
            parent[root_b] = root_a
            # TODO: Update the surviving root's size
            size[root_a] += size[root_b]

            return True


        for a, b in edges:
            if not union(a, b):
                return [a, b]