# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        output = []
        res = []
        level = 0
        def bfs(rootNode, level, res):
            if rootNode is None:
                return
            if len(res) == level:
                res.append([])
            res[level].append(rootNode.val)
            bfs(rootNode.left, level+1, res)
            bfs(rootNode.right, level+1, res)
        bfs(root, level, res)
        for lvl in res:
            if lvl:
                output.append(lvl[-1])
            else:
                continue
        return output


        

        