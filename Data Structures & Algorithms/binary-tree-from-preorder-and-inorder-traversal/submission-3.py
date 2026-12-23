# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        self.count = {}
        for i, v in enumerate(inorder):
            self.count[v] = i
        
        def build(prestart, inStart, inEnd):
            if inStart > inEnd:
                return None
            
            rootVal = preorder[prestart]
            root = TreeNode(rootVal)

            mid = self.count[rootVal]
            leftSize = mid - inStart
            root.left = build(
                prestart +1,
                inStart,
                mid - 1
            )
            root.right = build(
                prestart + leftSize +1,
                mid + 1,
                inEnd
            )
            return root
        return build(0, 0, len(inorder)-1)