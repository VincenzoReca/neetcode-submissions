# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        if root is None:
            return None

        curr = root
        prev = None

        while curr is not None:
            if key < curr.val:
                prev = curr
                curr = curr.left

            elif key > curr.val:
                prev = curr
                curr = curr.right

            else:
                if curr.right is None and curr.left is None:
                    if prev is None:
                        return None

                    if prev.left is curr:
                        prev.left = None
                    else:
                        prev.right = None

                elif curr.right is not None and curr.left is not None:
                    toIns = curr.right

                    smallest = toIns

                    while smallest.left is not None:
                        smallest = smallest.left

                    smallest.left = curr.left

                    if prev is None:
                        return toIns

                    if prev.left is curr:
                        prev.left = toIns
                    else:
                        prev.right = toIns

                else:
                    if prev is None:
                        if curr.right is None:
                            return curr.left
                        else:
                            return curr.right

                    if curr.right is None:
                        if prev.left is curr:
                            prev.left = curr.left
                        else:
                            prev.right = curr.left
                    else:
                        if prev.left is curr:
                            prev.left = curr.right
                        else:
                            prev.right = curr.right

                return root

        return root