# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        indices = {v: i for i, v in enumerate(inorder)}
        pre_idx = 0
        def dfs(in_l, in_r):
            nonlocal pre_idx
            if in_l > in_r:
                return None
            
            node = TreeNode(preorder[pre_idx])
            pre_idx += 1
            mid = indices[node.val]
            
            node.left = dfs(in_l, mid - 1)
            node.right = dfs(mid + 1, in_r)
            return node
        
        return dfs(0, len(inorder) - 1)