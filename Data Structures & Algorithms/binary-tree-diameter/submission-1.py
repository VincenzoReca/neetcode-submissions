# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        res = 0

        def dfs(node):
            nonlocal res
            if node is None:
                return 0
            right_branch = dfs(node.right)
            left_branch = dfs(node.left)
            curr_d = right_branch + left_branch
            res = max(curr_d, res)          
            return 1+max(right_branch, left_branch)
        dfs(root)
        return res