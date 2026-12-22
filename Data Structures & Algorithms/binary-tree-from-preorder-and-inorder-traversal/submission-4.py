# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        pre_idx = 0
        indices = {v: i for i, v in enumerate(inorder)}

        def dfs(in_l, in_r):
            nonlocal pre_idx
            if in_l > in_r:
                return None
            root = TreeNode(preorder[pre_idx])
            mid = indices[preorder[pre_idx]]
            pre_idx += 1
            root.left = dfs(in_l, mid - 1)
            root.right = dfs(mid + 1, in_r)
            return root
        
        return dfs(0, len(inorder) - 1)