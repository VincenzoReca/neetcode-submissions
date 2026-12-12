# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def sameTree(node1, node2):
            if node1 is None and node2 is None:
                return True
            if node1 is not None and node2 is None:
                return False
            if node1 is None and node2 is not None:
                return False
            else:
                if node1.val != node2.val:
                    return False
                return (sameTree(node1.right, node2.right) and sameTree(node1.left, node2.left))

        def dfs(node1, node2):
            if node1 is None:
                if node2 is None:
                    return True
                return False
            if sameTree(node1, node2):
                return True
            return dfs(node1.right, node2) or dfs(node1.left, node2)
        return dfs(root, subRoot)