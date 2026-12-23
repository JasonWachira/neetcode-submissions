# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def getHeight(self, root):
        if root is None:
            return 0
        return 1 + max(self.getHeight(root.right), self.getHeight(root.left))
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True
        rightHeight = self.getHeight(root.right)
        leftHeight = self.getHeight(root.left)
        if abs(rightHeight-leftHeight) > 1:
            return False
        rightBal = self.isBalanced(root.right)
        leftBal = self.isBalanced(root.left)
        if not rightBal or not leftBal:
            return False
        return True
        