# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        if root is None:
            return TreeNode(val)
        curr = root
        while curr is not None:
            if val < curr.val:
                if curr.left == None:
                    curr.left = TreeNode(val)
                    return root
                else:
                    curr = curr.left
            elif val > curr.val:
                if curr.right == None:
                    curr.right = TreeNode(val)
                    return root
                else:
                    curr = curr.right
        return root
