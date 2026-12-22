"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""
class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        clones = {}

        def dfs(curr):
            if curr in clones:
                return clones[curr]

            clone = Node(curr.val)
            clones[curr] = clone

            # TODO: Clone each neighbor
            for n in curr.neighbors:
                clone.neighbors.append(dfs(n))

            # TODO: Return the cloned node
            return clone

        return dfs(node) if node else None