# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        
        if not root:
            return 0

        curr_max = root.val
        queue = deque([[root, curr_max]])
        ans = 0

        
        
        while queue:
            node, curr_max = queue.popleft()

            if node.val >= curr_max:
                ans += 1
            
            curr_max = max(curr_max, node.val)
            
            if node.left:
                queue.append([node.left, curr_max])
            if node.right:
                queue.append([node.right, curr_max])
        return ans